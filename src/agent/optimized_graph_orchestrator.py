from typing import Any, Dict, List, TypedDict, Annotated, Sequence, Generator, Union
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage
from langchain_core.language_models import BaseChatModel
from langchain_core.tools import BaseTool
from langgraph.graph import StateGraph, END
from src.utils.logger import logger
from src.memory.wiki_manager import WikiManager
import json
import re

class AgentState(TypedDict):
    """
    State for the optimized multi-agent system.
    """
    question: str                 # User's original input
    intent: str                  # DATA_QUERY, STRUCTURE_QUERY, DB_OVERVIEW, INVALID
    keywords: List[str]          # Extracted keywords for context filtering
    relevant_schemas: str        # Filtered schema context
    sql_query: str               # Generated SQL
    status: str                  # SUCCESS, FAILURE
    error_reason: str            # Why generation failed
    reverse_engineered_prompt: str # SQL translated back to NL
    match: bool                  # Comparison result
    discrepancy_analysis: str    # How they differ
    attempts: int                # Retry counter
    raw_data: Any                # Database output
    final_answer: str            # Response to user

class OptimizedGraphAgent:
    """
    High-performance Graph-based SQL Orchestrator.
    Flow: Gatekeeper -> Context Filter -> Translator -> Validation Loop -> Guardrails -> Executor -> Responder
    """
    
    def __init__(self, llm: BaseChatModel, tools: Sequence[BaseTool], db_type: str = "SQLite", wiki_manager: WikiManager = None):
        self.llm = llm
        self.tools = tools
        self.db_type = db_type
        self.wiki_manager = wiki_manager
        self.tools_dict = {t.name: t for t in tools}
        
        logger.info(f"Initializing OptimizedGraphAgent for {db_type}...")
        
        # Build the Graph
        workflow = StateGraph(AgentState)
        
        # Define Nodes
        workflow.add_node("gatekeeper", self.gatekeeper_node)
        workflow.add_node("context_filter", self.context_filter_node)
        workflow.add_node("translator", self.translator_node)
        workflow.add_node("expert_translator", self.expert_translator_node)
        workflow.add_node("reverse_engineer", self.reverse_engineer_node)
        workflow.add_node("comparator", self.comparator_node)
        workflow.add_node("guardrails", self.guardrails_node)
        workflow.add_node("executor", self.executor_node)
        workflow.add_node("responder", self.responder_node)
        workflow.add_node("clarification", self.clarification_node)
        
        # Define Edges
        workflow.set_entry_point("gatekeeper")
        
        # Edge from Gatekeeper: Check if Valid
        workflow.add_conditional_edges(
            "gatekeeper",
            self.check_intent,
            {
                "valid": "context_filter",
                "invalid": END
            }
        )
        
        workflow.add_edge("context_filter", "translator")
        
        # Edge from Translator: SUCCESS -> reverse_engineer, FAILURE -> expert_translator
        workflow.add_conditional_edges(
            "translator",
            lambda x: "success" if x["status"] == "SUCCESS" else "failure",
            {
                "success": "reverse_engineer",
                "failure": "expert_translator"
            }
        )
        
        # Edge from Expert: SUCCESS -> reverse_engineer, FAILURE -> clarification
        workflow.add_conditional_edges(
            "expert_translator",
            lambda x: "success" if x["status"] == "SUCCESS" else "failure",
            {
                "success": "reverse_engineer",
                "failure": "clarification"
            }
        )
        
        workflow.add_edge("reverse_engineer", "comparator")
        
        # Edge from Comparator: Match -> guardrails, Mismatch -> expert_translator (with retry check)
        workflow.add_conditional_edges(
            "comparator",
            self.check_validation,
            {
                "match": "guardrails",
                "retry": "expert_translator",
                "terminal_failure": "clarification"
            }
        )
        
        workflow.add_edge("guardrails", "executor")
        
        # Edge from Executor: SUCCESS -> responder, FAILURE -> expert_translator (retry)
        workflow.add_conditional_edges(
            "executor",
            lambda x: "success" if x["status"] == "SUCCESS" else "retry",
            {
                "success": "responder",
                "retry": "expert_translator"
            }
        )
        
        workflow.add_edge("responder", END)
        workflow.add_edge("clarification", END)
        
        self.app = workflow.compile()
        logger.debug("Optimized Graph Orchestrator compiled successfully.")

    # --- Node Implementations ---

    def gatekeeper_node(self, state: AgentState) -> Dict[str, Any]:
        """Agent 1: Fast Intent Triage"""
        logger.info("Node: Gatekeeper starting...")
        prompt = f"""Analyze the user's request for database interaction.
Determine if it's a valid database query.
Extract keywords (tables, columns, concepts).

User Request: "{state['question']}"

Output ONLY a JSON object:
{{
  "intent": "DATA_QUERY" | "STRUCTURE_QUERY" | "DB_OVERVIEW" | "INVALID",
  "keywords": ["list", "of", "keywords"],
  "is_valid": true | false
}}"""
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        try:
            # Simple regex to extract JSON if LLM adds markdown
            match = re.search(r'\{.*\}', response.content, re.DOTALL)
            data = json.loads(match.group(0)) if match else json.loads(response.content)
            
            return {
                "intent": data.get("intent", "INVALID"),
                "keywords": data.get("keywords", []),
                "status": "SUCCESS" if data.get("is_valid") else "FAILURE"
            }
        except Exception as e:
            logger.error(f"Gatekeeper failed to parse response: {str(e)}")
            return {"intent": "INVALID", "status": "FAILURE"}

    def check_intent(self, state: AgentState) -> str:
        return "valid" if state["intent"] != "INVALID" else "invalid"

    def context_filter_node(self, state: AgentState) -> Dict[str, Any]:
        """Python Intermediary: Fast Schema Reduction"""
        logger.info("Node: Context Filter starting...")
        if not self.wiki_manager:
            return {"relevant_schemas": "No WikiManager available for filtering."}
            
        # Implementation of Keyword + Graph Walk
        keywords = [k.lower() for k in state["keywords"]]
        all_tables = self.wiki_manager.db.list_tables()
        relevant_tables = []
        
        # 1. Direct table name matching
        for table in all_tables:
            if table.lower() in keywords:
                relevant_tables.append(table)
        
        # 2. Heuristic keyword matching in schemas (if direct match is sparse)
        if len(relevant_tables) < 2:
            for table in all_tables:
                if any(k in table.lower() for k in keywords):
                    if table not in relevant_tables:
                        relevant_tables.append(table)
        
        # 3. Graph Walk (pull in FK relations)
        extra_tables = []
        for table in relevant_tables:
            fks = self.wiki_manager.db.get_foreign_keys(table)
            for fk in fks:
                ref_table = fk.get("referred_table")
                if ref_table and ref_table not in relevant_tables:
                    extra_tables.append(ref_table)
        
        final_table_list = list(set(relevant_tables + extra_tables))[:10] # Limit to 10 tables for speed
        
        schemas = []
        for table in final_table_list:
            schemas.append(f"Table: {table}\n{self.wiki_manager.db.get_table_schema(table)}")
            
        return {"relevant_schemas": "\n\n".join(schemas)}

    def translator_node(self, state: AgentState) -> Dict[str, Any]:
        """Agent 2: Fast NL-to-SQL"""
        logger.info("Node: Translator starting...")
        prompt = f"""Convert this natural language request into a valid {self.db_type} SQL query.
Type: {state['intent']}
Schema Context:
{state['relevant_schemas']}

User Request: "{state['question']}"

Rules:
1. Return SUCCESS or FAILURE.
2. If SUCCESS, provide the 'sql_query'.
3. If FAILURE, provide 'error_reason'.
4. Output ONLY JSON.

Example:
{{
  "status": "SUCCESS",
  "sql_query": "SELECT * FROM users",
  "explanation": "Gets all users"
}}"""

        response = self.llm.invoke([HumanMessage(content=prompt)])
        try:
            match = re.search(r'\{.*\}', response.content, re.DOTALL)
            data = json.loads(match.group(0)) if match else json.loads(response.content)
            return {
                "status": data.get("status", "FAILURE"),
                "sql_query": data.get("sql_query", ""),
                "error_reason": data.get("error_reason", ""),
                "final_answer": data.get("explanation", "")
            }
        except Exception:
            return {"status": "FAILURE", "error_reason": "Failed to parse Translator response"}

    def expert_translator_node(self, state: AgentState) -> Dict[str, Any]:
        """Agent 2.0: Expert Fallback (Currently same model)"""
        logger.info("Node: Expert Translator starting...")
        # TODO: Use a more capable model here in the future.
        
        error_context = f"Previous Error: {state.get('error_reason')}\nDiscrepancy: {state.get('discrepancy_analysis')}"
        
        prompt = f"""You are the Expert SQL Translator. Solve this complex database request.
{error_context}

Original Request: "{state['question']}"
Schema:
{state['relevant_schemas']}

Rules:
1. Deeply analyze relationships and logic.
2. Return JSON with 'status', 'sql_query', and 'explanation'.
3. If impossible, return 'FAILURE' with a detailed 'error_reason' for the user."""

        response = self.llm.invoke([HumanMessage(content=prompt)])
        try:
            match = re.search(r'\{.*\}', response.content, re.DOTALL)
            data = json.loads(match.group(0)) if match else json.loads(response.content)
            return {
                "status": data.get("status", "FAILURE"),
                "sql_query": data.get("sql_query", ""),
                "error_reason": data.get("error_reason", ""),
                "attempts": state.get("attempts", 0) + 1
            }
        except Exception:
            return {"status": "FAILURE", "error_reason": "Expert parsing failed"}

    def reverse_engineer_node(self, state: AgentState) -> Dict[str, Any]:
        """Agent 4: SQL -> NL"""
        logger.info("Node: Reverse Engineer starting...")
        prompt = f"""Translate this {self.db_type} SQL query back into plain English.
SQL: {state['sql_query']}

Describe exactly what this query does in terms of data retrieval."""
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        return {"reverse_engineered_prompt": response.content}

    def comparator_node(self, state: AgentState) -> Dict[str, Any]:
        """Agent 5: Intent Comparison"""
        logger.info("Node: Comparator starting...")
        prompt = f"""Compare the User's Intent with the Reverse-Engineered SQL meaning.
User Intent: "{state['question']}"
SQL Meaning: "{state['reverse_engineered_prompt']}"

Do they match semantically? 
Output JSON:
{{
  "match": true | false,
  "discrepancy_analysis": "Explain why if false"
}}"""
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        try:
            match_obj = re.search(r'\{.*\}', response.content, re.DOTALL)
            data = json.loads(match_obj.group(0)) if match_obj else json.loads(response.content)
            return {
                "match": data.get("match", False),
                "discrepancy_analysis": data.get("discrepancy_analysis", "")
            }
        except Exception:
            return {"match": False, "discrepancy_analysis": "Comparator parsing failure"}

    def check_validation(self, state: AgentState) -> str:
        if state["match"]:
            return "match"
        if state.get("attempts", 0) < 2:
            return "retry"
        return "terminal_failure"

    def guardrails_node(self, state: AgentState) -> Dict[str, Any]:
        """Final Security Check"""
        logger.info("Node: Guardrails starting...")
        sql = state["sql_query"].upper()
        harmful_keywords = ["ALTER", "DELETE", "DROP", "UPDATE", "INSERT", "TRUNCATE", "GRANT", "REVOKE", "EXEC"]
        
        for keyword in harmful_keywords:
            if re.search(rf"\b{keyword}\b", sql):
                logger.warning(f"Guardrails blocked query: {sql}")
                return {"status": "FAILURE", "error_reason": f"Prohibited operation detected: {keyword}"}
        
        # Enforce Limit if not present
        if "SELECT" in sql and "LIMIT" not in sql:
            new_sql = state["sql_query"] + " LIMIT 100"
            return {"status": "SUCCESS", "sql_query": new_sql}
            
        return {"status": "SUCCESS"}

    def executor_node(self, state: AgentState) -> Dict[str, Any]:
        """Agent 6: Database Execution"""
        logger.info("Node: Executor starting...")
        if state.get("status") == "FAILURE": # Caught by Guardrails
            return state

        try:
            result = self.tools_dict["execute_query"].invoke({"query": state["sql_query"]})
            if "Error" in str(result):
                return {
                    "status": "FAILURE",
                    "error_reason": str(result),
                    "attempts": state.get("attempts", 0) + 1
                }
            return {"status": "SUCCESS", "raw_data": result}
        except Exception as e:
            return {"status": "FAILURE", "error_reason": str(e), "attempts": state.get("attempts", 0) + 1}

    def responder_node(self, state: AgentState) -> Dict[str, Any]:
        """Agent 7: Response Formatting"""
        logger.info("Node: Responder starting...")
        prompt = f"""The user asked: "{state['question']}"
The database returned: {state['raw_data']}

Summarize this into a clear conversational response. Use Markdown tables if appropriate."""
        
        response = self.llm.invoke([HumanMessage(content=prompt)])
        return {"final_answer": response.content}

    def clarification_node(self, state: AgentState) -> Dict[str, Any]:
        """Final Failure Response"""
        logger.info("Node: Clarification starting...")
        return {"final_answer": f"I couldn't safely generate a query for your request. {state.get('error_reason') or state.get('discrepancy_analysis')}\n\nCould you please clarify your request?"}

    # --- Public API ---

    def query(self, user_input: str) -> str:
        initial_state = {
            "question": user_input,
            "attempts": 0,
            "match": False,
            "status": "PENDING"
        }
        result = self.app.invoke(initial_state)
        return result.get("final_answer", "No response generated.")

    def stream_query(self, user_input: str) -> Generator[Dict[str, Any], None, None]:
        initial_state = {
            "question": user_input,
            "attempts": 0,
            "match": False,
            "status": "PENDING"
        }
        for event in self.app.stream(initial_state, stream_mode="updates"):
            node_name = list(event.keys())[0]
            data = event[node_name]
            
            if node_name == "gatekeeper":
                yield {"type": "thought", "content": f"🎯 **Intent:** {data['intent']}"}
            elif node_name == "translator":
                if data["status"] == "SUCCESS":
                    yield {"type": "tool_call", "content": f"📜 **Proposed SQL:**\n`{data['sql_query']}`"}
            elif node_name == "comparator":
                if not data["match"]:
                    yield {"type": "thought", "content": f"🔄 **Validation Failed:** {data['discrepancy_analysis']}. Retrying..."}
            elif node_name == "responder":
                yield {"type": "answer", "content": data["final_answer"]}
            elif node_name == "clarification":
                yield {"type": "answer", "content": data["final_answer"]}
