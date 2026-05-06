import os
import re
import json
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
        """Extracts schema info and generates a Markdown representation and Cytoscape JSON."""
        logger.info("Starting Wiki generation...")
        try:
            raw_tables = self.db.list_tables()
            tables = sorted(raw_tables)
            logger.info(f"Found {len(tables)} tables to document.")
            
            wiki_content = ["# Database Wiki\n", "This document serves as the source of truth for the database schema.\n"]
            
            # Data for Cytoscape
            cy_elements = []
            
            for table in tables:
                logger.debug(f"Documenting table: {table}")
                schema = self.db.get_table_schema(table)
                
                # Markdown Part
                formatted_schema = "\n".join([f"  {line}" for line in schema.split("\n") if line.strip()])
                wiki_content.append(f"## Table: {table}")
                wiki_content.append(formatted_schema)
                wiki_content.append("") # Spacer

                # Cytoscape Node
                cy_elements.append({
                    "data": {"id": table, "label": table, "type": "table"}
                })
                
                # Relationship Extraction
                for line in schema.split("\n"):
                    if "FOREIGN KEY" in line and "REFERENCES" in line:
                        try:
                            # Extract target table
                            parts = line.split("REFERENCES")
                            target_raw = parts[1].split("(")[0].strip()
                            
                            # Only add relationship if the target table exists
                            if target_raw in raw_tables:
                                cy_elements.append({
                                    "data": {
                                        "id": f"{table}_{target_raw}",
                                        "source": table,
                                        "target": target_raw,
                                        "label": "fk"
                                    }
                                })
                        except:
                            continue
                
            full_wiki = "\n".join(wiki_content)
            cy_json = json.dumps(cy_elements)
            
            # Combine for storage
            combined_wiki = f"{full_wiki}\n\n### CYTOSCAPE_DATA\n```json\n{cy_json}\n```"
            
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
