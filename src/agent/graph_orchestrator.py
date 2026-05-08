from typing import Any, Dict, List, TypedDict, Annotated, Sequence, Generator
from langchain_core.messages import BaseMessage, HumanMessage, AIMessage, ToolMessage
from langchain_core.language_models import BaseChatModel
from langchain_core.tools import BaseTool
from langgraph.graph import StateGraph, END
from langgraph.prebuilt import create_react_agent
from src.utils.logger import logger
import json

class AgentState(TypedDict):
    """
    Global state for the multi-agent system.
    Deterministic state passing between nodes.
    """
    question: str                 # User's original input
    db_type: str                  # SQLite, MySQL, or PostgreSQL
    query_category: str           # Data, Metadata, or Performance
    identified_tables: List[str]  # Written by Researcher
    schema_context: str           # Written by Researcher
    generated_sql: str            # Written by Architect
    execution_result: str         # Written by Gatekeeper
    final_answer: str             # Written by Responder
    error_feedback: str           # Written by Gatekeeper (if query fails)
    attempts: int                 # Tracked to prevent infinite loops

class GraphDatabaseAgent:
    """
    Orchestrates the LLM reasoning loop using LangGraph Specialist Triad.
    """
    
    def __init__(self, llm: BaseChatModel, tools: Sequence[BaseTool], db_type: str = "SQLite", wiki_context: str = ""):
        self.llm = llm
        self.tools = tools
        self.db_type = db_type
        self.tools_dict = {t.name: t for t in tools}
        self.wiki_context = wiki_context
        logger.info(f"Initializing GraphDatabaseAgent for {db_type}...")
        
        # Specialist 1: The Researcher (Agent with Tools)
        research_tools = [self.tools_dict[n] for n in ["list_tables", "get_schema", "get_relationships", "search_tables", "get_index_metrics"]]
        
        researcher_system_prompt = f"""You are the Researcher (Librarian). 
Your goal is to gather ONLY the necessary schema information for the user's query.

DATABASE TYPE: {self.db_type}
DATABASE WIKI:
{self.wiki_context}

STRATEGY:
1. If the query is about "indexes", "redundant", or "performance", prioritize 'get_index_metrics'.
2. If table names are mentioned, use 'get_schema' directly.
3. If table names are ambiguous, use 'search_tables'.
4. DO NOT use 'list_tables' if the query is specific. Be efficient.
5. DO NOT write SQL or execute data queries. ONLY gather metadata.

Output a structured summary of the tables, columns, and index metrics needed for the Architect. STOP after gathering info."""

        self.researcher_agent = create_react_agent(llm, research_tools, state_modifier=researcher_system_prompt)
        
        # Build the Graph
        workflow = StateGraph(AgentState)
        
        # Define Nodes
        workflow.add_node("researcher", self.researcher_node)
        workflow.add_node("architect", self.architect_node)
        workflow.add_node("executor", self.executor_node)
        workflow.add_node("responder", self.responder_node)
        
        # Define Edges
        workflow.set_entry_point("researcher")
        workflow.add_edge("researcher", "architect")
        workflow.add_edge("architect", "executor")
        
        # Conditional Edge for Error Recovery
        workflow.add_conditional_edges(
            "executor",
            self.should_continue,
            {
                "retry": "architect",
                "end": "responder"
            }
        )
        
        workflow.add_edge("responder", END)
        
        self.app = workflow.compile()
        logger.debug("LangGraph Specialist Triad compiled successfully.")

    def researcher_node(self, state: AgentState) -> Dict[str, Any]:
        """
        The Librarian: Maps the problem space and identifies relevant schema.
        Efficiency: Only research what is relevant to the query.
        """
        logger.info("Node: Researcher starting...")
        
        user_prompt = f"Identify the schema information needed to answer this query: '{state['question']}'"
        inputs = {"messages": [HumanMessage(content=user_prompt)]}
        result = self.researcher_agent.invoke(inputs)
        
        # Extract the final answer from the researcher
        schema_context = result["messages"][-1].content
        logger.debug(f"Researcher identified schema: {schema_context[:200]}...")
        
        return {"schema_context": schema_context}

    def architect_node(self, state: AgentState) -> Dict[str, Any]:
        """
        The Architect: Translates schema context into a valid SQL query.
        """
        logger.info("Node: Architect starting...")
        
        error_part = f"\n\nPREVIOUS ERROR: {state.get('error_feedback')}\nPlease fix the SQL based on this error." if state.get('error_feedback') else ""
        
        # Add dialect-specific context
        dialect_hints = {
            "PostgreSQL": "For redundant indexes, you might need to check 'pg_index', 'pg_class', and 'pg_attribute'.",
            "MySQL": "For redundant indexes, check 'information_schema.statistics'. A redundant index is one where the column set is a prefix of another index.",
            "SQLite": "For redundant indexes, use 'PRAGMA index_list(table_name)' and 'PRAGMA index_info(index_name)' for each table."
        }
        hint = dialect_hints.get(self.db_type, "")

        prompt = f"""You are the Architect (SQL Expert). 
Write a valid {self.db_type} SQL SELECT query to answer: "{state['question']}"

Use the following SCHEMA CONTEXT provided by the Researcher:
{state['schema_context']}

DIALECT HINT: {hint}
{error_part}

Rules:
1. Output ONLY the raw SQL query. No markdown.
2. If you are asked to 'List tables with redundant indexes', write a query that identifies tables where one index is a subset of another.
3. Ensure JOIN keys are correct based on the schema."""

        response = self.llm.invoke([HumanMessage(content=prompt)])
        sql = response.content.strip().replace("```sql", "").replace("```", "")
        logger.debug(f"Architect generated SQL: {sql}")
        
        return {"generated_sql": sql}

    def executor_node(self, state: AgentState) -> Dict[str, Any]:
        """
        The Gatekeeper: Safely runs the query and verifies results.
        """
        logger.info("Node: Executor starting...")
        sql = state["generated_sql"]
        
        try:
            # Call the execute_query tool via invoke to respect the wrapper
            result = self.tools_dict["execute_query"].invoke({"query": sql})
            
            if "Error" in str(result):
                logger.warning(f"Executor encountered SQL Error: {result}")
                return {
                    "execution_result": str(result),
                    "error_feedback": str(result),
                    "attempts": state.get("attempts", 0) + 1
                }
            
            logger.info("Executor successfully retrieved data.")
            return {
                "execution_result": str(result),
                "error_feedback": "",
                "attempts": state.get("attempts", 0) + 1
            }
        except Exception as e:
            logger.error(f"Executor failed: {str(e)}")
            return {
                "execution_result": f"Error: {str(e)}",
                "error_feedback": str(e),
                "attempts": state.get("attempts", 0) + 1
            }

    def should_continue(self, state: AgentState) -> str:
        """Determines if we should retry or end."""
        # If success (no 'Error' in result) or too many attempts
        if "Error" not in state.get("execution_result", "") or state.get("attempts", 0) >= 3:
            return "end"
        
        logger.info(f"Retrying Architect (Attempt {state.get('attempts', 0) + 1})")
        return "retry"

    def responder_node(self, state: AgentState) -> Dict[str, Any]:
        """
        The Analyst: Summarizes the raw data or explains terminal errors.
        """
        logger.info("Node: Responder starting...")
        
        # Check if we ended due to terminal failure
        if state.get("error_feedback") and state.get("attempts", 0) >= 3:
            return {"final_answer": f"I attempted to generate a SQL query 3 times but the database returned an error: `{state['error_feedback']}`. \n\n**Technical Details:** The query I tried was: `{state['generated_sql']}`. \n\n**Suggestion:** The requested operation might be too complex for my current SQL generation or the schema information gathered was insufficient. Try rephrasing your question or checking for specific table names."}
        
        prompt = f"""You are the Data Analyst. 
The user asked: "{state['question']}"
The database returned: {state['execution_result']}

Summarize this data into a clear, concise natural language response. 
If the data is a list of rows, you can present it as a Markdown table or a bulleted list.
If the question was 'List tables with redundant indexes' and the results are empty, explain that no redundancy was found."""

        response = self.llm.invoke([HumanMessage(content=prompt)])
        return {"final_answer": response.content}

    def stream_query(self, user_input: str) -> Generator[Dict[str, Any], None, None]:
        """Streams graph events to the UI."""
        logger.info(f"Starting Graph Streamed query: {user_input}")
        
        initial_state = {
            "question": user_input,
            "db_type": self.db_type,
            "attempts": 0,
            "error_feedback": "",
            "schema_context": "",
            "generated_sql": "",
            "execution_result": "",
            "final_answer": ""
        }
        
        for event in self.app.stream(initial_state, stream_mode="updates"):
            # Identify which node just finished
            node_name = list(event.keys())[0]
            data = event[node_name]
            
            if node_name == "researcher":
                yield {"type": "thought", "content": f"🔍 **Researcher Context:**\n{data['schema_context']}"}
            elif node_name == "architect":
                yield {"type": "tool_call", "content": f"🏗️ **Architect SQL ({self.db_type}):**\n`{data['generated_sql']}`"}
            elif node_name == "executor":
                if data.get("error_feedback"):
                    yield {"type": "thought", "content": f"⚠️ **Execution failed:** {data['error_feedback']}. Retrying..."}
                else:
                    yield {"type": "thought", "content": "✅ **Query executed successfully.**"}
            elif node_name == "responder":
                yield {"type": "answer", "content": data["final_answer"]}

    def query(self, user_input: str) -> str:
        """Fallback synchronous method for CLI usage."""
        logger.info(f"Starting synchronous Graph query: {user_input}")
        
        initial_state = {
            "question": user_input,
            "db_type": self.db_type,
            "attempts": 0,
            "error_feedback": "",
            "schema_context": "",
            "generated_sql": "",
            "execution_result": "",
            "final_answer": ""
        }
        
        try:
            result = self.app.invoke(initial_state)
            return result.get("final_answer", "No final answer generated.")
        except Exception as e:
            logger.error(f"Error during synchronous Graph query: {str(e)}")
            raise

