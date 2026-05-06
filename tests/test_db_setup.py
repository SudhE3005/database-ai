import sqlite3
import os
from src.database.sqlite import SQLiteDatabase

def setup_test_db(db_path: str):
    """Sets up a sample credit/banking database for testing."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # Create tables
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        user_id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL
    )
    ''')
    
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS credit_cards (
        card_id INTEGER PRIMARY KEY,
        user_id INTEGER,
        card_number TEXT NOT NULL,
        limit_amount REAL,
        FOREIGN KEY (user_id) REFERENCES users(user_id)
    )
    ''')
    
    # Insert data
    cursor.execute("INSERT OR IGNORE INTO users (user_id, name, email) VALUES (1, 'John Doe', 'john@example.com')")
    cursor.execute("INSERT OR IGNORE INTO credit_cards (card_id, user_id, card_number, limit_amount) VALUES (1, 1, '1234-5678', 5000.0)")
    
    conn.commit()
    conn.close()

if __name__ == "__main__":
    db_path = "test_credit.db"
    setup_test_db(db_path)
    
    db = SQLiteDatabase(db_path)
    print(f"Tables: {db.list_tables()}")
    print("\nSchema for 'credit_cards':")
    print(db.get_table_schema("credit_cards"))
    
    print("\nExecuting query: SELECT * FROM users")
    print(db.execute_query("SELECT * FROM users"))
