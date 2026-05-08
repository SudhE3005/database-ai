import os
import sys
from pathlib import Path

# Add the project root to sys.path
sys.path.append(str(Path(__file__).parent.parent))

from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from src.database.mysql import MySQLDatabase
from src.tools.db_tools import create_db_tools
from src.agent.graph_orchestrator import GraphDatabaseAgent
from src.memory.wiki_manager import WikiManager
from src.utils.logger import logger

def main():
    logger.info("--- Starting Credit Database AI CLI ---")
    load_dotenv()
    
    # 1. Initialize Database (MySQL only)
    logger.info("Initializing MySQL connection...")
    db = MySQLDatabase(
        os.getenv("DB_HOST", "localhost"),
        os.getenv("DB_PORT", "3306"),
        os.getenv("DB_USER"),
        os.getenv("DB_PASSWORD"),
        os.getenv("DB_NAME")
    )
    
    # 2. Setup Memory (Wiki)
    logger.info("Initializing Wiki...")
    wiki_manager = WikiManager(db, wiki_path="data/wiki/db_wiki.md")
    wiki_context = wiki_manager.generate_wiki()
    
    # 3. Setup Tools
    logger.info("Creating DB tools...")
    tools = create_db_tools(db)
    
    # 4. Initialize LLM (Ollama)
    model_name = os.getenv("MODEL_NAME", "gemma4")
    logger.info(f"Connecting to Ollama model: {model_name}")
    
    llm = ChatOllama(
        model=model_name,
        temperature=0,
    )
    
    # 5. Initialize Agent with Wiki context
    logger.info("Initializing GraphDatabaseAgent...")
    agent = GraphDatabaseAgent(llm, tools, wiki_context=wiki_context)
    
    # 6. Interactive Loop
    print("\n--- Credit Database AI (Local) ---")
    print("Ask me anything about your data. Type 'exit' to quit.")
    
    while True:
        user_input = input("\nYou: ")
        if user_input.lower() in ["exit", "quit"]:
            break
            
        try:
            response = agent.query(user_input)
            print(f"\nAI: {response}")
        except Exception as e:
            print(f"\nError: {str(e)}")

if __name__ == "__main__":
    main()
