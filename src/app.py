import streamlit as st
import os
import json
from langchain_ollama import ChatOllama
from src.database.sqlite import SQLiteDatabase
from src.database.mysql import MySQLDatabase
from src.database.postgres import PostgresDatabase
from src.tools.db_tools import create_db_tools
from src.agent.graph_orchestrator import GraphDatabaseAgent
from src.memory.wiki_manager import WikiManager
from src.utils.logger import logger
from src.utils.connection_manager import save_connection, list_connections, get_connection, delete_connection

# --- Page Config ---
st.set_page_config(page_title="Credit Database AI", layout="wide")

# Initialize session state for messages and connection
if "messages" not in st.session_state:
    st.session_state.messages = []

# --- Sidebar: Database Connection ---
with st.sidebar:
    st.title("Settings")
    
    # Connection Management
    st.subheader("Saved Connections")
    saved_conns = list_connections()
    if saved_conns:
        conn_to_load = st.selectbox("Load Connection", ["Select..."] + list(saved_conns.keys()))
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Connect"):
                if conn_to_load != "Select...":
                    c = saved_conns[conn_to_load]
                    st.session_state.db_params = c
                    # Trigger connection logic by setting a flag
                    st.session_state.do_connect = True
        with col2:
            if st.button("Delete"):
                if conn_to_load != "Select...":
                    delete_connection(conn_to_load)
                    st.rerun()

    st.divider()
    st.subheader("New Connection")
    db_type = st.selectbox("Database Type", ["SQLite", "MySQL", "PostgreSQL"])
    
    if db_type == "SQLite":
        db_path_input = st.text_input("Database Path", "test_credit.db")
    else:
        host_input = st.text_input("Host", "localhost")
        port_input = st.text_input("Port", "3306" if db_type == "MySQL" else "5432")
        user_input_val = st.text_input("User")
        password_input = st.text_input("Password", type="password")
        dbname_input = st.text_input("Database Name")

    if st.button("Connect & Initialize Agent"):
        if db_type == "SQLite":
            st.session_state.db_params = {"db_type": "SQLite", "dbname_or_path": db_path_input}
        else:
            st.session_state.db_params = {
                "db_type": db_type,
                "host": host_input,
                "port": port_input,
                "user": user_input_val,
                "password": password_input,
                "dbname_or_path": dbname_input
            }
        st.session_state.do_connect = True

    # Save connection box (only shows if we just connected successfully)
    if "last_connected_params" in st.session_state:
        st.divider()
        st.subheader("Save this connection?")
        new_conn_name = st.text_input("Connection Name (e.g., 'Production')")
        if st.button("Save Connection"):
            logger.info(f"UI: Save Connection Button Clicked. Name input: '{new_conn_name}'")
            
            if new_conn_name:
                p = st.session_state.last_connected_params
                logger.info(f"UI: Triggering save_connection for '{new_conn_name}'")
                
                # Note: keys here should match what save_connection expects
                success = save_connection(
                    new_conn_name, 
                    p['db_type'], 
                    p.get('host', ''), 
                    p.get('port', ''), 
                    p.get('user', ''), 
                    p.get('password', ''), 
                    p['dbname_or_path']
                )
                
                if success:
                    logger.info(f"UI: Save successful for '{new_conn_name}'. Rerunning app.")
                    st.success(f"Connection '{new_conn_name}' saved!")
                    # Clear the params so the box disappears after saving
                    del st.session_state.last_connected_params
                    st.rerun()
                else:
                    logger.error("UI: save_connection returned False.")
                    st.error("Failed to save connection. Check app.log.")
            else:
                st.warning("Please enter a name.")

    st.divider()
    model_name = st.selectbox("Ollama Model", ["gemma4", "qwen2.5-coder"], index=0)

# --- Logic: Initialize Agent ---
if "show_map" not in st.session_state:
    st.session_state.show_map = False

if st.session_state.get("do_connect"):
    try:
        status = st.status("Initializing Database AI...")
        c = st.session_state.db_params
        
        with status:
            db_type_val = c['db_type']
            st.write(f"Connecting to {db_type_val} database...")
            logger.info(f"Attempting to connect to {db_type_val} database...")
            
            if db_type_val == "PostgreSQL":
                db = PostgresDatabase(c['host'], c['port'], c['user'], c['password'], c['dbname_or_path'])
            elif db_type_val == "MySQL":
                db = MySQLDatabase(c['host'], c['port'], c['user'], c['password'], c['dbname_or_path'])
            else:
                db = SQLiteDatabase(c['dbname_or_path'])
            
            st.write("Generating Database Wiki & ER Diagram...")
            # Generate Wiki
            logger.info("Generating Wiki for connected database...")
            wiki_manager = WikiManager(db, wiki_path="data/wiki/db_wiki.md")
            wiki_context = wiki_manager.generate_wiki()

            st.write("Setting up Agent tools...")
            logger.info("Initializing DB tools...")
            tools = create_db_tools(db)
            
            st.write(f"Connecting to Ollama ({model_name})...")
            logger.info(f"Connecting to Ollama model: {model_name}")
            llm = ChatOllama(model=model_name, temperature=0)
            
            st.write("Finalizing Agent reasoning engine...")
            logger.info("Initializing GraphDatabaseAgent...")
            st.session_state.agent = GraphDatabaseAgent(llm, tools, wiki_context=wiki_context)
            st.session_state.db = db # Store db for direct UI access (e.g. metrics)
            st.session_state.wiki = wiki_context
            st.session_state.messages = []
            st.session_state.show_map = True # Show map automatically on first connect
            
            # Store parameters for potential saving
            st.session_state.last_connected_params = c
            
            status.update(label="System Ready!", state="complete", expanded=False)
            del st.session_state.do_connect # Done with initialization
            
    except Exception as e:
        logger.error(f"Initialization Failed: {str(e)}")
        st.error(f"Initialization Failed: {str(e)}")
        if "do_connect" in st.session_state:
            del st.session_state.do_connect

# --- Main UI Layout ---
st.title("📊 Credit Database AI")
st.markdown("Multi-Agent Specialist Triad (Researcher, Architect, Gatekeeper)")

if "wiki" in st.session_state:
    with st.expander("🛠️ Database Discovery Tools", expanded=st.session_state.show_map):
        tab1, tab2, tab3 = st.tabs(["🗺️ Relational Map", "📖 Database Wiki", "📈 Index Metrics"])
        
        with tab1:
            st.subheader("Interactive ER Diagram")
            # Load the cytoscape data from the wiki directory if it exists
            graph_path = "data/wiki/graph_data.json"
            if os.path.exists(graph_path):
                try:
                    from streamlit_cytoscapejs import st_cytoscapejs
                    with open(graph_path, "r") as f:
                        elements = json.load(f)
                    
                    st_cytoscapejs(elements, stylesheet=[
                        {
                            'selector': 'node',
                            'style': {
                                'label': 'data(label)',
                                'background-color': '#007bff',
                                'color': '#fff',
                                'text-valign': 'center',
                                'text-halign': 'center',
                                'width': '80px',
                                'height': '40px',
                                'shape': 'round-rectangle'
                            }
                        },
                        {
                            'selector': 'edge',
                            'style': {
                                'width': 2,
                                'line-color': '#ccc',
                                'target-arrow-color': '#ccc',
                                'target-arrow-shape': 'triangle',
                                'curve-style': 'bezier',
                                'label': 'data(label)',
                                'font-size': '10px'
                            }
                        }
                    ], height="500px")
                except Exception as e:
                    st.error(f"Error rendering diagram: {str(e)}")
            else:
                st.info("No interactive diagram data available. Please re-initialize the wiki.")
        
        with tab2:
            st.markdown(st.session_state.wiki)

        with tab3:
            st.subheader("Database Index Metrics")
            try:
                # Use the db instance directly if available for full table list
                db_inst = st.session_state.get("db")
                agent_inst = st.session_state.get("agent")
                
                if db_inst and agent_inst and hasattr(agent_inst, "tools_dict"):
                    table_names = db_inst.list_tables()
                    metrics_tool = agent_inst.tools_dict.get("get_index_metrics")
                    
                    if table_names and metrics_tool:
                        st.info(f"Showing metrics for all {len(table_names)} tables.")
                        for t in table_names:
                            with st.expander(f"Table: {t}"):
                                metrics = metrics_tool.func(t)
                                st.markdown(metrics)
                    else:
                        st.info("No tables found or metrics tool missing.")
                elif agent_inst and hasattr(agent_inst, "tools_dict"):
                    # Fallback to tool-based discovery if db instance is missing
                    tables_tool = agent_inst.tools_dict.get("list_tables")
                    metrics_tool = agent_inst.tools_dict.get("get_index_metrics")
                    
                    if tables_tool and metrics_tool:
                        tables_output = tables_tool.func()
                        table_names = []
                        if "Tables in database: " in tables_output:
                            table_names = tables_output.split("Tables in database: ")[1].split(", ")
                        elif "First 20: " in tables_output:
                            part = tables_output.split("First 20: ")[1]
                            table_names = part.split("...")[0].split(", ")
                        
                        for t in table_names:
                            t = t.strip()
                            if not t: continue
                            with st.expander(f"Table: {t}"):
                                metrics = metrics_tool.func(t)
                                st.markdown(metrics)
            except Exception as e:
                st.error(f"Could not load index metrics: {str(e)}")
    st.divider()

# --- Main UI: Chatbot ---
if "agent" in st.session_state:
    # Display Chat History
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat Input
    if prompt := st.chat_input("Ask about your data..."):
        logger.info(f"User Prompt: {prompt}")
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            full_response = ""
            thought_container = st.container()
            
            try:
                # Use Graph Streamed Query
                for chunk in st.session_state.agent.stream_query(prompt):
                    if chunk["type"] == "thought":
                        with thought_container:
                            st.info(chunk["content"])
                    elif chunk["type"] == "tool_call":
                        with thought_container:
                            st.code(chunk["content"])
                    elif chunk["type"] == "tool_result":
                        pass
                
            except Exception as e:
                st.error(f"Error: {str(e)}")
