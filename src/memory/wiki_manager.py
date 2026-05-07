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

    def generate_wiki_only(self, table_list: list = None) -> str:
        """Extracts schema info and generates only the Markdown representation."""
        logger.info("Starting Wiki (Markdown) generation...")
        try:
            raw_tables = table_list if table_list is not None else self.db.list_tables()
            tables = sorted(raw_tables)
            wiki_content = ["# Database Wiki\n", "This document serves as the source of truth for the database schema.\n"]
            
            for table in tables:
                schema = self.db.get_table_schema(table)
                formatted_schema = "\n".join([f"  {line}" for line in schema.split("\n") if line.strip()])
                wiki_content.append(f"## Table: {table}")
                wiki_content.append(formatted_schema)
                wiki_content.append("") # Spacer
                
            full_wiki = "\n".join(wiki_content)
            
            # Persist to file
            os.makedirs(os.path.dirname(self.wiki_path), exist_ok=True)
            with open(self.wiki_path, "w") as f:
                f.write(full_wiki)
                
            return full_wiki
        except Exception as e:
            logger.error(f"Error during Wiki Markdown generation: {str(e)}")
            raise

    def generate_er_data_only(self, table_list: list = None) -> list:
        """Extracts schema info and generates only the Cytoscape JSON structure."""
        logger.info("Starting ER Diagram data generation...")
        try:
            raw_tables = table_list if table_list is not None else self.db.list_tables()
            cy_elements = []
            
            for table in raw_tables:
                # Cytoscape Node
                cy_elements.append({
                    "data": {"id": table, "label": table, "type": "table"}
                })
                
                # Relationship Extraction (Lightweight)
                try:
                    fks = self.db.get_foreign_keys(table)
                    for fk in fks:
                        target_table = fk.get("referred_table")
                        if target_table in raw_tables:
                            cy_elements.append({
                                "data": {
                                    "id": f"{table}_{target_table}",
                                    "source": table,
                                    "target": target_table,
                                    "label": "fk"
                                }
                            })
                except Exception as e:
                    logger.warning(f"Could not extract foreign keys for {table}: {str(e)}")
                    continue
            
            # Persist to file
            graph_path = os.path.join(os.path.dirname(self.wiki_path), "graph_data.json")
            os.makedirs(os.path.dirname(graph_path), exist_ok=True)
            with open(graph_path, "w") as f:
                json.dump(cy_elements, f)
                
            return cy_elements
        except Exception as e:
            logger.error(f"Error during ER data generation: {str(e)}")
            raise

    def generate_wiki(self) -> str:
        """Compatibility method: Generates both and returns wiki string."""
        tables = self.db.list_tables()
        self.generate_er_data_only(table_list=tables)
        return self.generate_wiki_only(table_list=tables)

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
