import os
import sys
from pathlib import Path

# Add the project root to sys.path
sys.path.append(str(Path(__file__).parent.parent))

from dotenv import load_dotenv
from langchain_ollama import ChatOllama
from src.database.sqlite import SQLiteDatabase
from src.database.mysql import MySQLDatabase
from src.database.postgres import PostgresDatabase
from src.tools.db_tools import create_db_tools
from src.agent.graph_orchestrator import GraphDatabaseAgent
from src.memory.wiki_manager import WikiManager
from src.utils.logger import logger

def main():
    logger.info("--- Starting Credit Database AI CLI ---")
    load_dotenv()
    
    # 1. Initialize Database
    db_type = os.getenv("DB_TYPE", "sqlite").lower()
    logger.info(f"Configured DB_TYPE: {db_type}")
    
    if db_type == "sqlite":
        db_path = os.getenv("DATABASE_PATH", "test_credit.db")
        if not os.path.exists(db_path):
            logger.error(f"SQLite database file '{db_path}' not found.")
            print(f"Error: Database file '{db_path}' not found. Run 'python3 tests/test_db_setup.py' first.")
            return
        db = SQLiteDatabase(db_path)
    elif db_type == "mysql":
        db = MySQLDatabase(
            os.getenv("DB_HOST", "localhost"),
            os.getenv("DB_PORT", "3306"),
            os.getenv("DB_USER"),
            os.getenv("DB_PASSWORD"),
            os.getenv("DB_NAME")
        )
    elif db_type == "postgres":
        db = PostgresDatabase(
            os.getenv("DB_HOST", "localhost"),
            os.getenv("DB_PORT", "5432"),
            os.getenv("DB_USER"),
            os.getenv("DB_PASSWORD"),
            os.getenv("DB_NAME")
        )
    else:
        logger.error(f"Unsupported DB_TYPE: {db_type}")
        print(f"Unsupported DB_TYPE: {db_type}")
        return
    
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
