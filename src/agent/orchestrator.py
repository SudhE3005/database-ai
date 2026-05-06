from typing import Any, Sequence, Generator, Dict
from langchain_core.language_models import BaseChatModel
from langchain_core.tools import BaseTool
from langchain.agents import create_agent
from langchain_core.messages import AIMessage, ToolMessage
from src.utils.logger import logger

class DatabaseAgent:
    """
    Orchestrates the LLM reasoning loop using LangChain/LangGraph.
    Designed to be modular and provider-agnostic.
    """
    
    def __init__(self, llm: BaseChatModel, tools: Sequence[BaseTool], wiki_context: str = ""):
        self.llm = llm
        self.tools = tools
        self.wiki_context = wiki_context
        logger.info("Initializing DatabaseAgent...")
        
        system_prompt = f"""You are a Senior Data Analyst who helps users query their database.
            
DATABASE WIKI (Schema Map):
{wiki_context}

Your goal is to provide accurate answers by following these steps:
1. **THINK DEEPLY**: Analyze the user's request. Which entities (e.g., transactions, users) are they asking about?
2. **DISCOVER**: 
   - Check the DATABASE WIKI first.
   - If the exact table name is not obvious (e.g., they say 'transactions' but you see nothing named exactly 'transactions'), use the `search_tables` tool.
   - If you are still unsure, use `list_tables` to see everything available.
3. **PLAN**: Once you have the correct table name, use `get_schema` to see columns and foreign keys. Use `find_referencing_tables` for relational questions.
4. **EXECUTE**: Write and run a SELECT query. 
5. **SELF-CORRECTION**: If a tool returns an error, DO NOT GIVE UP. Analyze the error and retry. If you hallucinate a tool name, look at the available tools list in the error message and use a valid one.

IMPORTANT: Your priority is to find the data. If one tool fails, try another. Only SELECT queries are allowed. Always reason step-by-step."""

        try:
            self.agent = create_agent(
                model=llm,
                tools=tools,
                system_prompt=system_prompt
            )
            logger.debug("LangChain agent created successfully.")
        except Exception as e:
            logger.error(f"Failed to create LangChain agent: {str(e)}")
            raise
        
    def stream_query(self, user_input: str) -> Generator[Dict[str, Any], None, None]:
        """
        Executes the reasoning loop and yields intermediate steps (thoughts, tool calls).
        """
        logger.info(f"Starting streamed query: {user_input}")
        # Using stream_mode="values" gives us the full state after each node execution
        try:
            for event in self.agent.stream({"messages": [("human", user_input)]}, stream_mode="values"):
                if "messages" in event:
                    last_msg = event["messages"][-1]
                    
                    if isinstance(last_msg, AIMessage):
                        if last_msg.tool_calls:
                            # Yield tool calls
                            for tc in last_msg.tool_calls:
                                logger.debug(f"Agent requested tool: {tc['name']} with args: {tc['args']}")
                                yield {"type": "tool_call", "content": f"Running tool: {tc['name']}({tc['args']})"}
                        elif last_msg.content:
                            # Yield agent thoughts/reasoning
                            logger.debug(f"Agent thought: {last_msg.content}")
                            yield {"type": "thought", "content": last_msg.content}
                    
                    elif isinstance(last_msg, ToolMessage):
                        # Yield tool results (optional, can be noisy)
                        logger.debug(f"Tool result received: {str(last_msg.content)[:100]}...")
                        yield {"type": "tool_result", "content": f"Result: {str(last_msg.content)[:200]}..."}
        except Exception as e:
            logger.error(f"Error during streamed query: {str(e)}")
            raise

    def query(self, user_input: str) -> str:
        """Fallback synchronous method."""
        logger.info(f"Starting synchronous query: {user_input}")
        try:
            response = self.agent.invoke({
                "messages": [("human", user_input)]
            })
            final_content = response["messages"][-1].content
            logger.info("Synchronous query completed successfully.")
            logger.debug(f"Final response: {final_content}")
            return final_content
        except Exception as e:
            logger.error(f"Error during synchronous query: {str(e)}")
            raise
