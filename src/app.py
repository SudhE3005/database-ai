import streamlit as st
import os
import sys
from pathlib import Path

# Add the project root to sys.path
sys.path.append(str(Path(__file__).parent.parent))

from langchain_ollama import ChatOllama
from src.database.postgres import PostgresDatabase
from src.database.mysql import MySQLDatabase
from src.database.sqlite import SQLiteDatabase
from src.tools.db_tools import create_db_tools
from src.agent.orchestrator import DatabaseAgent
from src.agent.graph_orchestrator import GraphDatabaseAgent
from src.memory.wiki_manager import WikiManager
from src.utils.logger import logger
from src.utils.connection_manager import save_connection, load_connections, delete_connection
import streamlit.components.v1 as components

def generate_cytoscape_html(elements_json, title="Database ER Diagram"):
    """Generates a complete, standalone HTML string for the Cytoscape diagram."""
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>{{title}}</title>
        <script src="https://cdnjs.cloudflare.com/ajax/libs/cytoscape/3.26.0/cytoscape.min.js"></script>
        <style>
            body {{ font-family: sans-serif; background-color: #0e1117; color: #ffffff; margin: 0; padding: 20px; }}
            #cy {{ width: 100%; height: 800px; background-color: #0e1117; border: 1px solid #31333f; border-radius: 8px; }}
            .header {{ margin-bottom: 20px; }}
            .instructions {{ font-size: 0.9em; color: #888; margin-bottom: 10px; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>{{title}}</h1>
            <div class="instructions">💡 Click a table to highlight its connections. Scroll to Zoom, Drag to Pan.</div>
        </div>
        <div id="cy" style="width: 100%; height: 600px; background-color: #0e1117; border: 1px solid #31333f; border-radius: 8px;"></div>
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
                                'padding': '20px',
                                'height': 'wrap-padd',
                                'shape': 'round-rectangle',
                                'border-width': 2,
                                'border-color': '#ffffff',
                                'text-wrap': 'wrap',
                                'text-max-width': '500px'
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


def render_mermaid(mermaid_code):
    # This is now a fallback if needed, but we'll use Cytoscape
    pass

st.set_page_config(page_title="Credit Database AI", layout="wide")
logger.info("--- Starting Credit Database AI Streamlit App ---")
logger.info(f"Current Working Directory: {os.getcwd()}")

st.title("🤖 Credit Database AI")
st.markdown("Query your data using natural language and local LLM reasoning.")

# --- Sidebar: Connection Settings ---
with st.sidebar:
    st.header("Database Connection")
    
    # Load saved connections
    saved_conns = load_connections()
    conn_options = ["New Connection"] + list(saved_conns.keys())
    selected_conn = st.selectbox("Select Saved Connection", conn_options)
    
    # Default values based on selection
    if selected_conn != "New Connection":
        c = saved_conns[selected_conn]
        db_type_val = c["db_type"]
        host_val = c.get("host", "localhost")
        port_val = c.get("port", "")
        user_val = c.get("user", "")
        pass_val = c.get("password", "")
        name_val = c.get("dbname_or_path", "")
    else:
        db_type_val = "PostgreSQL"
        host_val = "localhost"
        port_val = "5432"
        user_val = ""
        pass_val = ""
        name_val = ""

    db_type = st.selectbox("DB Type", ["PostgreSQL", "MySQL", "SQLite"], index=["PostgreSQL", "MySQL", "SQLite"].index(db_type_val))
    
    if db_type in ["PostgreSQL", "MySQL"]:
        host = st.text_input("Host", value=host_val)
        port = st.text_input("Port", value=port_val)
        user = st.text_input("Username", value=user_val)
        password = st.text_input("Password", type="password", value=pass_val)
        dbname = st.text_input("Database Name", value=name_val)
        connect_btn = st.button("Connect & Initialize Wiki")
    else:
        db_path = st.text_input("SQLite DB Path", value=name_val if name_val else "test_credit.db")
        connect_btn = st.button("Connect & Initialize Wiki")

    # Save connection section (only visible after a successful connection)
    if st.session_state.get("last_connected_params"):
        st.divider()
        st.subheader("💾 Save This Connection")
        new_conn_name = st.text_input("Connection Name", placeholder="e.g., 'Production DB'")
        
        # We use a key for the button to make its state more stable in Streamlit
        if st.button("Save for Future Use", key="save_conn_btn"):
            # IMMEDIATE LOGGING to confirm the click reached the code
            logger.info(f"UI: Save Connection Button Clicked. Name input: '{new_conn_name}'")
            
            if new_conn_name:
                p = st.session_state.last_connected_params
                logger.info(f"UI: Triggering save_connection for '{new_conn_name}'")
                
                success = save_connection(
                    new_conn_name, 
                    p['type'], 
                    p['host'], 
                    p['port'], 
                    p['user'], 
                    p['pass'], 
                    p['name']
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

if connect_btn:
    try:
        status = st.status("Initializing Database AI...")
        
        with status:
            st.write(f"Connecting to {db_type} database...")
            logger.info(f"Attempting to connect to {db_type} database...")
            
            if db_type == "PostgreSQL":
                db = PostgresDatabase(host, port, user, password, dbname)
            elif db_type == "MySQL":
                db = MySQLDatabase(host, port, user, password, dbname)
            else:
                db = SQLiteDatabase(db_path)
            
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
            st.session_state.wiki = wiki_context
            st.session_state.messages = []
            st.session_state.show_map = True # Show map automatically on first connect
            
            # Store parameters for potential saving
            st.session_state.last_connected_params = {
                "type": db_type,
                "host": host if db_type != "SQLite" else "",
                "port": port if db_type != "SQLite" else "",
                "user": user if db_type != "SQLite" else "",
                "pass": password if db_type != "SQLite" else "",
                "name": dbname if db_type != "SQLite" else db_path
            }
            
            status.update(label="Initialization Complete!", state="complete", expanded=False)
            logger.info("Agent initialization complete.")
            st.success("Ready! You can now ask questions about your data.")
    except Exception as e:
        logger.error(f"Connection or Initialization failed: {str(e)}")
        st.error(f"Initialization failed: {str(e)}")

# --- Schema Overlay (Toggleable) ---
if "wiki" in st.session_state:
    col1, col2 = st.columns([0.8, 0.2])
    with col1:
        if st.session_state.show_map:
            st.subheader("📊 Database Schema & Wiki")
        else:
            st.info("💡 Database initialized. Use the toggle to view the schema.")
    with col2:
        if st.button("🗺️ Toggle Map", use_container_width=True):
            st.session_state.show_map = not st.session_state.show_map
            logger.info(f"UI: Schema Map toggled {'ON' if st.session_state.show_map else 'OFF'}")
            st.rerun()

    if st.session_state.show_map:
        with st.container(border=True):
            tab1, tab2, tab3 = st.tabs(["📊 Interactive Diagram", "📝 Detailed Wiki", "📈 Storage & Indexes"])
            
            with tab1:
                # ... (Existing Cytoscape logic)
                wiki_text = st.session_state.wiki
                if "### CYTOSCAPE_DATA" in wiki_text:
                    try:
                        cy_json = wiki_text.split("```json")[1].split("```")[0].strip()
                        
                        col_a, col_b = st.columns([0.7, 0.3])
                        with col_a:
                            st.info("💡 Click a table to highlight its connections. Scroll to Zoom, Drag to Pan.")
                        with col_b:
                            # Feature: Download Interactive HTML
                            full_html = generate_cytoscape_html(cy_json)
                            st.download_button(
                                label="💾 Download Interactive HTML",
                                data=full_html,
                                file_name="database_er_diagram.html",
                                mime="text/html",
                                use_container_width=True
                            )
                        
                        render_cytoscape(cy_json)
                    except Exception as e:
                        st.error(f"Error rendering diagram: {str(e)}")
                else:
                    st.info("No interactive diagram data available. Please re-initialize the wiki.")
            
            with tab2:
                st.markdown(st.session_state.wiki)

            with tab3:
                st.subheader("Database Index Metrics")
                try:
                    # We use the db instance from the agent's tools to fetch fresh data
                    # Extract the database object from the closure if possible, or use the last connected one
                    # For simplicity in the UI, we'll iterate through tables and show their indexes
                    tables = st.session_state.agent.tools[0].func() # list_tables tool
                    if "Tables in database:" in tables:
                        table_names = tables.split(": ")[1].split(", ")
                        for t in table_names:
                            with st.expander(f"Table: {t}"):
                                # Call the get_index_metrics tool directly for the UI
                                metrics = st.session_state.agent.tools[4].func(t)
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
            thought_container = st.container()
            response_container = st.empty()
            
            try:
                final_response = ""
                with thought_container:
                    # Use an expander for internal reasoning to keep the UI clean but accessible
                    with st.expander("Agent Reasoning & Tool Calls", expanded=True):
                        # custom style for thoughts
                        thought_style = """
                        <style>
                        .thought-block {
                            font-size: 0.85rem;
                            color: #666;
                            line-height: 1.4;
                            margin-bottom: 8px;
                            font-style: italic;
                        }
                        .tool-block {
                            font-size: 0.8rem;
                            color: #444;
                            background-color: #f0f2f6;
                            padding: 4px 8px;
                            border-radius: 4px;
                            margin-bottom: 4px;
                            font-family: monospace;
                        }
                        </style>
                        """
                        st.markdown(thought_style, unsafe_allow_html=True)
                        
                        for event in st.session_state.agent.stream_query(prompt):
                            if event["type"] == "thought":
                                st.markdown(f'<div class="thought-block">{event["content"]}</div>', unsafe_allow_html=True)
                                # We treat the last 'thought' as the final response if no tool results or further messages follow
                                final_response = event["content"]
                            elif event["type"] == "tool_call":
                                st.markdown(f'<div class="tool-block">🛠️ {event["content"]}</div>', unsafe_allow_html=True)
                            elif event["type"] == "tool_result":
                                st.markdown(f'<div class="thought-block" style="color: #888;">⤷ {event["content"]}</div>', unsafe_allow_html=True)

                # Display final response clearly
                response_container.markdown(final_response)
                st.session_state.messages.append({"role": "assistant", "content": final_response})
                
            except Exception as e:
                st.error(f"Error: {str(e)}")
else:
    st.info("Please enter your database credentials in the sidebar to begin.")
