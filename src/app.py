import streamlit as st
import os
import sys
import json
import concurrent.futures
from pathlib import Path
import streamlit.components.v1 as components

# Add the project root to sys.path
sys.path.append(str(Path(__file__).parent.parent))

from langchain_ollama import ChatOllama
from src.database.sqlite import SQLiteDatabase
from src.database.mysql import MySQLDatabase
from src.database.postgres import PostgresDatabase
from src.tools.db_tools import create_db_tools
from src.agent.graph_orchestrator import GraphDatabaseAgent
from src.memory.wiki_manager import WikiManager
from src.utils.logger import logger
from src.utils.connection_manager import save_connection, list_connections, get_connection, delete_connection

def generate_cytoscape_html(elements_json, title="Database ER Diagram"):
    """Generates a complete, standalone HTML string for the Cytoscape diagram."""
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>{{title}}</title>
        <script src="https://cdnjs.cloudflare.com/ajax/libs/cytoscape/3.26.0/cytoscape.min.js"></script>
        <style>
            body {{ font-family: sans-serif; background-color: #0e1117; color: #ffffff; margin: 0; padding: 10px; }}
            #cy {{ width: 100%; height: 600px; background-color: #0e1117; border: 1px solid #31333f; border-radius: 8px; }}
            .instructions {{ font-size: 0.85em; color: #888; margin-bottom: 10px; }}
        </style>
    </head>
    <body>
        <div class="instructions">💡 Click a table to highlight connections. Scroll to Zoom, Drag to Pan.</div>
        <div id="cy"></div>
        <script>
            document.addEventListener('DOMContentLoaded', function() {{
                const cy = cytoscape({{
                    container: document.getElementById('cy'),
                    elements: {elements_json},
                    style: [
                        {{
                            selector: 'node',
                            style: {{
                                'label': 'data(label)',
                                'color': '#ffffff',
                                'background-color': '#00d4ff',
                                'text-valign': 'center',
                                'text-halign': 'center',
                                'font-size': '12px',
                                'width': 'wrap-padd',
                                'padding': '15px',
                                'height': 'wrap-padd',
                                'shape': 'round-rectangle',
                                'border-width': 2,
                                'border-color': '#ffffff',
                                'text-wrap': 'wrap',
                                'text-max-width': '180px'
                            }}
                        }},
                        {{
                            selector: 'edge',
                            style: {{
                                'width': 2,
                                'line-color': '#4a4e69',
                                'target-arrow-color': '#4a4e69',
                                'target-arrow-shape': 'triangle',
                                'curve-style': 'bezier',
                                'label': 'data(label)',
                                'font-size': '10px',
                                'color': '#888',
                                'text-rotation': 'autorotate'
                            }}
                        }},
                        {{
                            selector: '.highlighted',
                            style: {{
                                'background-color': '#ff007c',
                                'line-color': '#ff007c',
                                'target-arrow-color': '#ff007c',
                                'border-color': '#ffffff',
                                'color': '#ffffff',
                                'font-weight': 'bold',
                                'opacity': 1,
                                'z-index': 999
                            }}
                        }},
                        {{
                            selector: '.faded',
                            style: {{
                                'opacity': 0.15,
                                'text-opacity': 0.05
                            }}
                        }}
                    ],
                    layout: {{
                        name: 'cose',
                        animate: false,
                        nodeRepulsion: 1000000,
                        idealEdgeLength: 200,
                        nodeOverlap: 50,
                        refresh: 20,
                        fit: true,
                        padding: 40,
                        nodeDimensionsIncludeLabels: true
                    }}
                }});

                // Interactivity: Click to highlight neighbors
                cy.on('tap', 'node', function(e) {{
                    const node = e.target;
                    const neighborhood = node.neighborhood().add(node);

                    cy.elements().addClass('faded').removeClass('highlighted');
                    neighborhood.removeClass('faded').addClass('highlighted');
                }});

                cy.on('tap', function(e) {{
                    if (e.target === cy) {{
                        cy.elements().removeClass('faded').removeClass('highlighted');
                    }}
                }});
            }});
        </script>
    </body>
    </html>
    """

def render_cytoscape(elements_json):
    """Renders interactive Cytoscape.js diagram in Streamlit."""
    html_code = generate_cytoscape_html(elements_json)
    components.html(html_code, height=650, scrolling=False)

# --- Page Config ---
st.set_page_config(page_title="Credit Database AI", layout="wide")

# Initialize session state for messages and connection
if "messages" not in st.session_state:
    st.session_state.messages = []
if "init_results" not in st.session_state:
    st.session_state.init_results = {}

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

def task_wrapper(name, func, *args, **kwargs):
    """Wraps a task to capture success/failure and return a structured result."""
    try:
        result = func(*args, **kwargs)
        return {"name": name, "status": "success", "data": result, "error": None}
    except Exception as e:
        logger.error(f"Task '{name}' failed: {str(e)}")
        return {"name": name, "status": "failed", "data": None, "error": str(e)}

# --- Logic: Initialize Agent ---
if "show_map" not in st.session_state:
    st.session_state.show_map = False

if st.session_state.get("do_connect"):
    try:
        status = st.status("Initializing Database AI (Parallel Mode)...")
        c = st.session_state.db_params
        
        with status:
            db_type_val = c['db_type']
            st.write(f"Connecting to {db_type_val} database...")
            
            if db_type_val == "PostgreSQL":
                db = PostgresDatabase(c['host'], c['port'], c['user'], c['password'], c['dbname_or_path'])
            elif db_type_val == "MySQL":
                db = MySQLDatabase(c['host'], c['port'], c['user'], c['password'], c['dbname_or_path'])
            else:
                db = SQLiteDatabase(c['dbname_or_path'])
            
            wiki_manager = WikiManager(db, wiki_path="data/wiki/db_wiki.md")
            tools_list = create_db_tools(db)
            metrics_tool = next((t for t in tools_list if t.name == "get_index_metrics"), None)
            
            def collect_all_metrics(db_inst, tool):
                if not tool:
                    return "Metrics tool not available for this database type."
                tables = db_inst.list_tables()
                all_metrics = {}
                for t in tables:
                    all_metrics[t] = tool.invoke({"table_name": t})
                return all_metrics

            st.write("🚀 Starting parallel discovery tasks...")

            # Fetch table list once to share across threads
            shared_tables = db.list_tables()

            with concurrent.futures.ThreadPoolExecutor(max_workers=3) as executor:
                # Define tasks
                future_to_task = {
                    executor.submit(task_wrapper, "Wiki", wiki_manager.generate_wiki_only, shared_tables): "Wiki",
                    executor.submit(task_wrapper, "ER Diagram", wiki_manager.generate_er_data_only, shared_tables): "ER Diagram",
                    executor.submit(task_wrapper, "Index Metrics", collect_all_metrics, db, metrics_tool): "Index Metrics"
                }                
                results = {}
                for future in concurrent.futures.as_completed(future_to_task):
                    res = future.result()
                    results[res["name"]] = res
                    status_icon = "✅" if res["status"] == "success" else "❌"
                    st.write(f"{status_icon} {res['name']} discovery complete.")

            # Process Results
            wiki_res = results.get("Wiki")
            er_res = results.get("ER Diagram")
            metrics_res = results.get("Index Metrics")

            st.session_state.init_results = results

            if wiki_res and wiki_res["status"] == "success":
                wiki_context = wiki_res["data"]
            else:
                wiki_context = "Wiki generation failed. Limited context available."
                st.warning("⚠️ Wiki generation failed. Agent may have limited context.")

            st.write(f"Connecting to Ollama ({model_name})...")
            llm = ChatOllama(model=model_name, temperature=0)
            
            st.session_state.agent = GraphDatabaseAgent(llm, tools_list, db_type=db_type_val, wiki_context=wiki_context)
            st.session_state.db = db
            st.session_state.wiki = wiki_context
            st.session_state.er_elements = er_res["data"] if er_res and er_res["status"] == "success" else None
            st.session_state.metrics_data = metrics_res["data"] if metrics_res and metrics_res["status"] == "success" else None
            
            st.session_state.messages = []
            st.session_state.show_map = True
            st.session_state.last_connected_params = c
            
            status.update(label="System Ready!", state="complete", expanded=False)
            del st.session_state.do_connect
            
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
            er_res = st.session_state.init_results.get("ER Diagram")
            if er_res and er_res["status"] == "success":
                elements = st.session_state.er_elements
                if elements:
                    col1, col2 = st.columns([0.7, 0.3])
                    with col1:
                        st.info("💡 Click a table to highlight connections. Scroll to Zoom, Drag to Pan.")
                    with col2:
                        full_html = generate_cytoscape_html(json.dumps(elements), title=f"ER Diagram")
                        st.download_button("💾 Download Interactive HTML", full_html, "er_diagram.html", "text/html")
                    render_cytoscape(json.dumps(elements))
            else:
                st.error(f"ER Diagram generation failed: {er_res.get('error') if er_res else 'Unknown error'}")
        
        with tab2:
            wiki_res = st.session_state.init_results.get("Wiki")
            if wiki_res and wiki_res["status"] == "success":
                st.markdown(st.session_state.wiki)
            else:
                st.error(f"Wiki generation failed: {wiki_res.get('error') if wiki_res else 'Unknown error'}")

        with tab3:
            st.subheader("Database Index Metrics")
            metrics_res = st.session_state.init_results.get("Index Metrics")
            if metrics_res and metrics_res["status"] == "success":
                metrics_data = st.session_state.metrics_data
                if metrics_data:
                    for t, m in metrics_data.items():
                        with st.expander(f"Table: {t}"):
                            st.markdown(m)
            else:
                st.error(f"Index metrics collection failed: {metrics_res.get('error') if metrics_res else 'Unknown error'}")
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
                    elif chunk["type"] == "answer":
                        full_response = chunk["content"]
                        response_placeholder.markdown(full_response)
                
                # Persistence: Add to history after streaming finishes
                if full_response:
                    st.session_state.messages.append({"role": "assistant", "content": full_response})
                
            except Exception as e:
                st.error(f"Error: {str(e)}")
