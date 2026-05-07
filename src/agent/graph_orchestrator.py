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
    
    def __init__(self, llm: BaseChatModel, tools: Sequence[BaseTool], wiki_context: str = ""):
        self.llm = llm
        self.tools = tools
        self.tools_dict = {t.name: t for t in tools}
        self.wiki_context = wiki_context
        logger.info("Initializing GraphDatabaseAgent (Specialist Triad)...")
        
        # Specialist 1: The Researcher (Agent with Tools)
        research_tools = [self.tools_dict[n] for n in ["list_tables", "get_schema", "get_relationships", "search_tables"]]
        self.researcher_agent = create_react_agent(llm, research_tools)
        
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
        """
        logger.info("Node: Researcher starting...")
        
        prompt = f"""You are the Researcher (Librarian). 
Identify all tables and columns needed to answer this question: "{state['question']}"

DATABASE WIKI:
{self.wiki_context}

NOTE: The interactive ER diagram (Cytoscape graph) data is stored at 'data/wiki/graph_data.json'.

Step 1: Use 'search_tables' if names are ambiguous.
Step 2: Use 'get_schema' to see columns.
Step 3: Use 'get_relationships' if joins are needed.

Once you have the schema details, output a summary and STOP. DO NOT WRITE SQL."""

        inputs = {"messages": [HumanMessage(content=prompt)]}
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
        
        prompt = f"""You are the Architect (SQL Expert). 
Write a valid SQL SELECT query to answer: "{state['question']}"

Use the following SCHEMA CONTEXT provided by the Researcher:
{state['schema_context']}
{error_part}

Rules:
1. Output ONLY the raw SQL query.
2. Do not include markdown code blocks or explanations.
3. Only use tables and columns identified in the schema context.
4. Ensure JOIN keys are correct based on the schema."""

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
            # Call the execute_query tool directly
            result = self.tools_dict["execute_query"].func(sql)
            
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
        # If success (no error feedback) or too many attempts
        if not state.get("error_feedback") or state.get("attempts", 0) >= 3:
            return "end"
        
        logger.info(f"Retrying Architect (Attempt {state.get('attempts', 0) + 1})")
        return "retry"

    def responder_node(self, state: AgentState) -> Dict[str, Any]:
        """
        The Analyst: Summarizes the raw data into a natural language response.
        """
        logger.info("Node: Responder starting...")
        
        if state.get("error_feedback") and state.get("attempts", 0) >= 3:
            return {"final_answer": f"I attempted to retrieve the data but encountered repeated errors: {state['error_feedback']}"}
        
        prompt = f"""You are the Data Analyst. 
The user asked: "{state['question']}"
The database returned: {state['execution_result']}

Summarize this data into a clear, concise natural language response. 
If the data is a list of rows, you can present it as a Markdown table or a bulleted list."""

        response = self.llm.invoke([HumanMessage(content=prompt)])
        return {"final_answer": response.content}

    def stream_query(self, user_input: str) -> Generator[Dict[str, Any], None, None]:
        """Streams graph events to the UI."""
        logger.info(f"Starting Graph Streamed query: {user_input}")
        
        initial_state = {
            "question": user_input,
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
                yield {"type": "thought", "content": f"🔍 **Researcher identified schema:**\n{data['schema_context']}"}
            elif node_name == "architect":
                yield {"type": "tool_call", "content": f"🏗️ **Architect generated SQL:**\n`{data['generated_sql']}`"}
            elif node_name == "executor":
                if data.get("error_feedback"):
                    yield {"type": "thought", "content": f"⚠️ **Execution failed:** {data['error_feedback']}. Retrying..."}
                else:
                    yield {"type": "thought", "content": "✅ **Query executed successfully. Processing results...**"}
            elif node_name == "responder":
                yield {"type": "thought", "content": data["final_answer"]}

    def query(self, user_input: str) -> str:
        """Fallback synchronous method for CLI usage."""
        logger.info(f"Starting synchronous Graph query: {user_input}")
        
        initial_state = {
            "question": user_input,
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

