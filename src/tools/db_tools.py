from langchain.tools import tool
from src.database.base import BaseDatabase
from src.utils.logger import logger

def create_db_tools(db: BaseDatabase):
    """
    Wraps our modular database into LangChain tools.
    Note: We use closures to inject the specific database instance.
    """
    
    @tool
    def list_tables() -> str:
        """Get a list of all tables in the database. Use this ONLY if you have no idea what tables exist."""
        logger.info("Tool called: list_tables")
        try:
            tables = db.list_tables()
            if len(tables) > 20:
                # Truncate and suggest search_tables to avoid overwhelming the LLM
                summary = ", ".join(tables[:20])
                return f"Total tables: {len(tables)}. First 20: {summary}... \nTIP: The list is long. Please use 'search_tables' with a keyword to find specific tables."
            return f"Tables in database: {', '.join(tables)}"
        except Exception as e:
            logger.error(f"Error in list_tables tool: {str(e)}")
            return f"Error listing tables: {str(e)}"
        
    @tool
    def get_schema(table_name: str) -> str:
        """
        Get the schema (columns, types, and FOREIGN KEYS) for a specific table.
        Use this to understand the structure of a table and its direct relationships.
        """
        logger.info(f"Tool called: get_schema for table: {table_name}")
        try:
            return db.get_table_schema(table_name)
        except Exception as e:
            logger.error(f"Error in get_schema tool for {table_name}: {str(e)}")
            return f"Error getting schema for {table_name}: {str(e)}"
            
    @tool
    def get_relationships(table_name: str) -> str:
        """
        Find all tables that have a foreign key relationship with the specified table.
        Use this when asked about 'references', 'foreign keys', or 'connections' to a table.
        """
        logger.info(f"Tool called: get_relationships for table: {table_name}")
        try:
            all_tables = db.list_tables()
            referencing_tables = []
            for t in all_tables:
                schema = db.get_table_schema(t)
                if f"REFERENCES {table_name}" in schema:
                    referencing_tables.append(t)

            if not referencing_tables:
                return f"No tables found that explicitly reference '{table_name}'."
            return f"The following tables reference '{table_name}': {', '.join(referencing_tables)}"
        except Exception as e:
            logger.error(f"Error in get_relationships tool: {str(e)}")
            return f"Error finding relationships: {str(e)}"

    @tool
    def execute_query(query: str) -> str:
        """
        Execute a SQL query against the database and return results.
        Use this only after you have confirmed the schema.
        SAFETY: Only SELECT queries are allowed. Destructive commands (DROP, DELETE, etc.) are blocked.
        """
        logger.info(f"Tool called: execute_query with SQL: {query}")
        
        # Guardrails: Block destructive commands
        forbidden_keywords = ["DROP", "DELETE", "TRUNCATE", "UPDATE", "INSERT", "ALTER", "CREATE", "GRANT", "REVOKE"]
        upper_query = query.upper()
        for kw in forbidden_keywords:
            if kw in upper_query:
                logger.warning(f"Blocked potentially destructive query: {query}")
                return f"Error: The command '{kw}' is not allowed for security reasons. Only SELECT queries are permitted."

        try:
            results = db.execute_query(query)
            if not results:
                logger.info("Tool execute_query returned no results.")
                return "Query returned no results."
            logger.info(f"Tool execute_query returned {len(results)} rows.")
            return str(results)
        except Exception as e:
            logger.error(f"Error in execute_query tool: {str(e)}")
            return f"Error executing query: {str(e)}. Please check your SQL syntax and table/column names, then try again with a corrected query."

    @tool
    def get_index_metrics(table_name: str) -> str:
        """
        Fetch information about indexes and their storage size for a specific table.
        Use this when asked about database performance, indexing, or storage consumption.
        """
        logger.info(f"Tool called: get_index_metrics for table: {table_name}")
        try:
            indexes = db.get_index_info(table_name)
            if not indexes:
                return f"No indexes found for table '{table_name}'."
            
            # Create a clean Markdown table
            headers = ["Index Name", "Unique", "Columns", "Type", "Cardinality/Size"]
            rows = []
            for idx in indexes:
                rows.append([
                    idx.get('name', 'N/A'),
                    "✅" if idx.get('unique') else "❌",
                    idx.get('columns', 'N/A'),
                    idx.get('type', 'BTREE'),
                    str(idx.get('cardinality') or idx.get('size') or 'N/A')
                ])
            
            table_str = f"| {' | '.join(headers)} |\n| {' | '.join(['---'] * len(headers))} |\n"
            for row in rows:
                table_str += f"| {' | '.join(map(str, row))} |\n"
                
            return f"### Index Metrics for `{table_name}`\n\n{table_str}"
        except Exception as e:
            logger.error(f"Error in get_index_metrics tool for {table_name}: {str(e)}")
            return f"Error fetching index metrics: {str(e)}"
            
    @tool
    def search_tables(keyword: str) -> str:
        """
        Search for tables that contain a specific keyword in their name.
        Use this if the user mentions a table (e.g., 'transactions') but you don't see an exact match in your list.
        """
        logger.info(f"Tool called: search_tables with keyword: {keyword}")
        try:
            all_tables = db.list_tables()
            matches = [t for t in all_tables if keyword.lower() in t.lower()]
            if not matches:
                return f"No tables found matching keyword '{keyword}'. Try listing all tables."
            return f"Tables matching '{keyword}': {', '.join(matches)}"
        except Exception as e:
            logger.error(f"Error in search_tables tool: {str(e)}")
            return f"Error searching tables: {str(e)}"

    return [list_tables, get_schema, execute_query, get_relationships, get_index_metrics, search_tables]
