import json
import os
from src.utils.logger import logger

# Ensure the connections file is always in the project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CONNECTIONS_FILE = os.path.join(BASE_DIR, "connections.json")

def save_connection(name, db_type, host, port, user, password, dbname_or_path):
    """Saves connection details to a local JSON file."""
    logger.info(f"MANAGER: Attempting to save connection: {name} (Type: {db_type}) to {CONNECTIONS_FILE}")
    connections = load_connections()
    
    connections[name] = {
        "db_type": db_type,
        "host": host,
        "port": port,
        "user": user,
        "password": password,
        "dbname_or_path": dbname_or_path
    }
    
    try:
        with open(CONNECTIONS_FILE, "w") as f:
            json.dump(connections, f, indent=4)
        logger.info(f"Successfully wrote connection '{name}' to {CONNECTIONS_FILE}")
        return True
    except Exception as e:
        logger.error(f"Failed to write to {CONNECTIONS_FILE}: {str(e)}")
        return False

def list_connections():
    """Alias for load_connections to match UI expectations."""
    return load_connections()

def get_connection(name):
    """Retrieves a single connection by name."""
    return load_connections().get(name)

def load_connections():
    """Loads all saved connections."""
    logger.debug(f"Loading connections from {CONNECTIONS_FILE}")
    if not os.path.exists(CONNECTIONS_FILE):
        logger.debug(f"{CONNECTIONS_FILE} not found. Returning empty dict.")
        return {}
    try:
        with open(CONNECTIONS_FILE, "r") as f:
            conns = json.load(f)
            logger.debug(f"Loaded {len(conns)} connections.")
            return conns
    except Exception as e:
        logger.error(f"Failed to load connections from {CONNECTIONS_FILE}: {str(e)}")
        return {}

def delete_connection(name):
    """Deletes a saved connection."""
    connections = load_connections()
    if name in connections:
        del connections[name]
        with open(CONNECTIONS_FILE, "w") as f:
            json.dump(connections, f, indent=4)
        return True
    return False
