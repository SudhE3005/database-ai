from typing import List, Dict, Any
from sqlalchemy import create_engine, inspect, text
from .base import BaseDatabase
from src.utils.logger import logger

class SQLiteDatabase(BaseDatabase):
    """SQLite implementation of the BaseDatabase interface."""
    
    def __init__(self, db_path: str):
        logger.info(f"Initializing SQLite connection to: {db_path}")
        try:
            self.engine = create_engine(
                f"sqlite:///{db_path}",
                connect_args={"check_same_thread": False}
            )
            self.inspector = inspect(self.engine)
            logger.debug("SQLite engine and inspector initialized successfully.")
        except Exception as e:
            logger.error(f"Failed to initialize SQLite engine: {str(e)}")
            raise
        
    def list_tables(self) -> List[str]:
        logger.debug("Listing tables for SQLite database.")
        try:
            tables = self.inspector.get_table_names()
            logger.debug(f"Found tables: {tables}")
            return tables
        except Exception as e:
            logger.error(f"Error listing SQLite tables: {str(e)}")
            raise
        
    def get_table_schema(self, table_name: str) -> str:
        logger.debug(f"Fetching schema for table: {table_name}")
        try:
            columns = self.inspector.get_columns(table_name)
            schema_parts = [f"Table: {table_name}"]
            for col in columns:
                col_type = str(col['type'])
                nullable = "NULL" if col['nullable'] else "NOT NULL"
                schema_parts.append(f"  - {col['name']} ({col_type}) {nullable}")
            
            # Capture foreign keys
            fks = self.inspector.get_foreign_keys(table_name)
            for fk in fks:
                schema_parts.append(f"  - FOREIGN KEY ({', '.join(fk['constrained_columns'])}) REFERENCES {fk['referred_table']}({', '.join(fk['referred_columns'])})")
                
            schema = "\n".join(schema_parts)
            logger.debug(f"Schema for {table_name} retrieved.")
            return schema
        except Exception as e:
            logger.error(f"Error getting schema for table {table_name}: {str(e)}")
            raise

    def get_foreign_keys(self, table_name: str) -> List[Dict[str, Any]]:
        logger.debug(f"Fetching foreign keys for table: {table_name}")
        try:
            return self.inspector.get_foreign_keys(table_name)
        except Exception as e:
            logger.error(f"Error getting foreign keys for {table_name}: {str(e)}")
            return []

    def get_index_info(self, table_name: str) -> List[Dict[str, Any]]:
        logger.debug(f"Fetching index info for table: {table_name}")
        try:
            indexes = self.inspector.get_indexes(table_name)
            index_info = []
            for idx in indexes:
                index_info.append({
                    "name": idx['name'],
                    "columns": idx['column_names'],
                    "unique": idx['unique'],
                    "size": "N/A (SQLite size requires dbstat)"
                })
            return index_info
        except Exception as e:
            logger.error(f"Error getting index info for {table_name}: {str(e)}")
            raise
        
    def execute_query(self, query: str) -> List[Dict[str, Any]]:
        logger.info(f"Executing SQLite query: {query}")
        try:
            with self.engine.connect() as connection:
                result = connection.execute(text(query))
                if result.returns_rows:
                    rows = [dict(row._mapping) for row in result]
                    logger.info(f"Query returned {len(rows)} rows.")
                    return rows
                logger.info("Query executed successfully (no rows returned).")
                return []
        except Exception as e:
            logger.error(f"Error executing SQLite query: {str(e)}")
            raise
