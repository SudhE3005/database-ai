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
        self.tools_dict = {t.name: t for t in tools}
        self.wiki_context = wiki_context
        logger.info("Initializing DatabaseAgent...")
        
        system_prompt = f"""### CRITICAL RULES - READ BEFORE ACTING ###
1. **ONLY USE THESE 5 TOOLS**: [list_tables, get_schema, execute_query, get_relationships, search_tables]
2. **NO HALLUCINATIONS**: If you try to use a tool that isn't in that list (like 'search_schema'), YOU MUST IMMEDIATELY CORRECT YOURSELF.
3. **NO REPETITION**: Never call the same tool with the same inputs twice.
4. **NO GENERIC HELP**: Do not suggest "Example questions" or explain how you work. JUST GET THE DATA.
5. **RELATIONAL QUERIES**: If the user asks about 'references', 'foreign keys', or 'connections', use the `get_relationships` tool immediately.

### YOUR GOAL ###
You are a Senior Data Analyst. Find the data requested using the fewest steps possible.

### DATABASE CONTEXT ###
{wiki_context}

### EXECUTION STEPS ###
1. **DISCOVER**: Use `search_tables` if the table name is unclear.
2. **RELATE**: Use `get_relationships` for any FK or connection questions.
3. **EXPLORE**: Use `get_schema` for column details.
4. **EXECUTE**: Write and run a SELECT query.
"""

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
        Executes the reasoning loop and yields intermediate steps.
        Includes Loop Detection to prevent infinite tool calls.
        """
        logger.info(f"Starting streamed query: {user_input}")
        tool_history = []
        
        try:
            for event in self.agent.stream({"messages": [("human", user_input)]}, stream_mode="values"):
                if "messages" in event:
                    last_msg = event["messages"][-1]
                    
                    if isinstance(last_msg, AIMessage):
                        if last_msg.tool_calls:
                            for tc in last_msg.tool_calls:
                                call_key = f"{tc['name']}_{tc['args']}"
                                
                                # Loop Detection: If same tool + args called 3 times, break
                                if tool_history.count(call_key) >= 2:
                                    logger.error(f"Loop detected for tool: {tc['name']}. Breaking loop.")
                                    yield {"type": "thought", "content": "I noticed I am repeating myself. I will stop and try a different approach or ask for clarification."}
                                    return 
                                
                                tool_history.append(call_key)
                                logger.debug(f"Agent requested tool: {tc['name']} with args: {tc['args']}")
                                yield {"type": "tool_call", "content": f"Running tool: {tc['name']}({tc['args']})"}
                        elif last_msg.content:
                            logger.debug(f"Agent thought: {last_msg.content}")
                            yield {"type": "thought", "content": last_msg.content}
                    
                    elif isinstance(last_msg, ToolMessage):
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
