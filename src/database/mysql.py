from typing import List, Dict, Any
from sqlalchemy import create_engine, inspect, text
from .base import BaseDatabase
from src.utils.logger import logger

class MySQLDatabase(BaseDatabase):
    """MySQL implementation of the BaseDatabase interface."""
    
    def __init__(self, host, port, user, password, dbname):
        # Clean inputs to prevent trailing space errors
        host = str(host).strip()
        port = str(port).strip()
        user = str(user).strip()
        password = str(password).strip()
        dbname = str(dbname).strip()
        
        # Using pymysql as the driver
        self.url = f"mysql+pymysql://{user}:{password}@{host}:{port}/{dbname}"
        masked_url = f"mysql+pymysql://{user}:***@{host}:{port}/{dbname}"
        logger.info(f"Initializing MySQL connection: {masked_url}")
        
        try:
            self.engine = create_engine(self.url)
            self.inspector = inspect(self.engine)
            logger.debug("MySQL engine and inspector initialized successfully.")
        except Exception as e:
            logger.error(f"Failed to initialize MySQL engine: {str(e)}")
            raise
        
    def list_tables(self) -> List[str]:
        logger.debug("Listing tables for MySQL database.")
        try:
            tables = self.inspector.get_table_names()
            logger.debug(f"Found tables: {tables}")
            return tables
        except Exception as e:
            logger.error(f"Error listing MySQL tables: {str(e)}")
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
        query = text("""
            SELECT 
                INDEX_NAME AS name,
                NON_UNIQUE = 0 AS `unique`,
                GROUP_CONCAT(COLUMN_NAME ORDER BY SEQ_IN_INDEX) AS columns,
                INDEX_TYPE AS type,
                MAX(CARDINALITY) AS cardinality
            FROM information_schema.STATISTICS
            WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = :table_name
            GROUP BY INDEX_NAME, NON_UNIQUE, INDEX_TYPE
        """)
        try:
            with self.engine.connect() as connection:
                result = connection.execute(query, {"table_name": table_name})
                return [dict(row._mapping) for row in result]
        except Exception as e:
            logger.error(f"Error getting index info for {table_name}: {str(e)}")
            raise
        
    def execute_query(self, query: str) -> List[Dict[str, Any]]:
        logger.info(f"Executing MySQL query: {query}")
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
            logger.error(f"Error executing MySQL query: {str(e)}")
            raise
