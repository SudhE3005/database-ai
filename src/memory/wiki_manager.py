import os
from src.database.base import BaseDatabase
from src.utils.logger import logger

class WikiManager:
    """
    Manages the 'Database Wiki' - a semantic map of tables and relationships.
    This serves as a long-term memory for the database structure.
    """
    
    def __init__(self, db: BaseDatabase, wiki_path: str = "data/wiki/db_wiki.md"):
        self.db = db
        self.wiki_path = wiki_path
        logger.info(f"WikiManager initialized with path: {self.wiki_path}")

    def generate_wiki(self) -> str:
        """Extracts schema info and generates a Markdown representation."""
        logger.info("Starting Wiki generation...")
        try:
            raw_tables = self.db.list_tables()
            tables = sorted(raw_tables)
            logger.info(f"Found {len(tables)} tables to document.")
            wiki_content = ["# Database Wiki\n", "This document serves as the source of truth for the database schema.\n"]
            
            mermaid_definitions = []
            mermaid_relationships = []
            
            # Helper to make strings Mermaid-safe (alphanumeric + underscore only)
            import re
            def make_safe(text):
                # Replace everything not alphanumeric or underscore with underscore
                safe = re.sub(r'[^a-zA-Z0-9_]', '_', text)
                # Mermaid identifiers cannot start with a digit
                if safe and safe[0].isdigit():
                    safe = "t_" + safe
                return safe

            # Keep track of safe names to map them back if needed
            safe_to_raw = {make_safe(t): t for t in tables}
            indexed_safe_tables = set(safe_to_raw.keys())
            
            for table in tables:
                logger.debug(f"Documenting table: {table}")
                schema = self.db.get_table_schema(table)
                
                # Markdown Part
                formatted_schema = "\n".join([f"  {line}" for line in schema.split("\n") if line.strip()])
                wiki_content.append(f"## Table: {table}")
                wiki_content.append(formatted_schema)
                wiki_content.append("") # Spacer

                # Mermaid ER Part
                safe_table = make_safe(table)
                
                # Table Definition
                table_def = [f"    {safe_table} {{"]
                for line in schema.split("\n"):
                    # Match column lines like: - col_name (TYPE) NULL
                    if line.strip().startswith("-") and "(" in line and "FOREIGN KEY" not in line:
                        try:
                            # Cleanly extract name and type
                            parts = line.strip().lstrip("- ").split(" ")
                            col_name = make_safe(parts[0])
                            # Extract type from between parentheses
                            type_match = re.search(r'\((.*?)\)', line)
                            col_type = make_safe(type_match.group(1)) if type_match else "unknown"
                            table_def.append(f"        {col_type} {col_name}")
                        except:
                            continue
                table_def.append("    }")
                mermaid_definitions.append("\n".join(table_def))
                
                # Relationship Extraction
                for line in schema.split("\n"):
                    if "FOREIGN KEY" in line and "REFERENCES" in line:
                        try:
                            # Extract the table being referred to
                            parts = line.split("REFERENCES")
                            target_raw = parts[1].split("(")[0].strip()
                            target_safe = make_safe(target_raw)
                            
                            # Only add relationship if the target table exists in our current index
                            # Mermaid 10+ crashes if a relationship points to a non-existent definition
                            if target_safe in indexed_safe_tables:
                                mermaid_relationships.append(f"    {safe_table} ||--o{{ {target_safe} : fk")
                        except:
                            continue
                
            full_wiki = "\n".join(wiki_content)
            
            # Build the Mermaid string
            mermaid_content = ["erDiagram"]
            mermaid_content.extend(mermaid_definitions)
            mermaid_content.extend(sorted(list(set(mermaid_relationships))))
            mermaid_str = "\n".join(mermaid_content)
            
            # Combine for storage
            combined_wiki = f"{full_wiki}\n\n### ER Diagram\n```mermaid\n{mermaid_str}\n```"
            
            # Persist to file
            os.makedirs(os.path.dirname(self.wiki_path), exist_ok=True)
            with open(self.wiki_path, "w") as f:
                f.write(combined_wiki)
            
            logger.info(f"Wiki generation complete. Saved to {self.wiki_path}")
            return combined_wiki
        except Exception as e:
            logger.error(f"Error during Wiki generation: {str(e)}")
            raise

    def load_wiki(self) -> str:
        """Loads the wiki from disk if it exists, otherwise generates it."""
        if os.path.exists(self.wiki_path):
            logger.info(f"Loading existing Wiki from {self.wiki_path}")
            try:
                with open(self.wiki_path, "r") as f:
                    return f.read()
            except Exception as e:
                logger.error(f"Error reading Wiki file: {str(e)}")
        
        logger.info("Wiki file not found or unreadable. Generating new Wiki.")
        return self.generate_wiki()
