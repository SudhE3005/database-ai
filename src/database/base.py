from abc import ABC, abstractmethod
from typing import List, Dict, Any

class BaseDatabase(ABC):
    """Abstract interface for database interactions."""
    
    @abstractmethod
    def list_tables(self) -> List[str]:
        """Return a list of all table names in the database."""
        pass
        
    @abstractmethod
    def get_table_schema(self, table_name: str) -> str:
        """Return a text representation of the table schema."""
        pass

    @abstractmethod
    def get_foreign_keys(self, table_name: str) -> List[Dict[str, Any]]:
        """Return a list of foreign key relationships for a given table."""
        pass
        
    @abstractmethod
    def get_index_info(self, table_name: str) -> List[Dict[str, Any]]:
        """Return information about indexes for a table, including size if supported."""
        pass

    @abstractmethod
    def execute_query(self, query: str) -> List[Dict[str, Any]]:
        """Execute a SQL query and return results as a list of dictionaries."""
        pass
