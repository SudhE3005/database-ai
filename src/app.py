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
from src.memory.wiki_manager import WikiManager
from src.utils.logger import logger
from src.utils.connection_manager import save_connection, load_connections, delete_connection
import streamlit.components.v1 as components

def render_mermaid(mermaid_code):
    """Renders Mermaid.js diagram in Streamlit with increased text limits and updated components."""
    # Add layout directive if not present
    if "direction LR" not in mermaid_code:
        mermaid_code = mermaid_code.replace("erDiagram", "erDiagram\n    direction LR")
        
    html_code = f"""
    <div class="mermaid" style="width: 100%; height: 100%;">
        {mermaid_code}
    </div>
    <script type="module">
        import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.esm.min.mjs';
        mermaid.initialize({{ 
            startOnLoad: true,
            theme: 'dark',
            themeVariables: {{
                'primaryColor': '#BB86FC',
                'primaryTextColor': '#fff',
                'primaryBorderColor': '#7C4DFF',
                'lineColor': '#F8F8F2',
                'secondaryColor': '#03DAC6',
                'tertiaryColor': '#3700B3',
                'mainBkg': '#121212',
                'nodeBorder': '#fff',
                'clusterBkg': '#1e1e1e',
                'titleColor': '#fff',
                'attributeColor': '#fff'
            }},
            maxTextSize: 1000000,
            securityLevel: 'loose',
            er: {{ useMaxWidth: false }}
        }});
    </script>
    """
    # Using st.components.v1.html is the standard for custom scripts.
    # If your environment specifically asks for st.iframe, we ensure the content is wrapped correctly.
    components.html(html_code, height=800, scrolling=True)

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
    if "last_connected_params" in st.session_state:
        st.divider()
        st.subheader("💾 Save This Connection")
        new_conn_name = st.text_input("Connection Name (e.g., 'Production DB')")
        if st.button("Save for Future Use"):
            logger.info(f"Save button clicked for connection name: {new_conn_name}")
            if new_conn_name:
                p = st.session_state.last_connected_params
                logger.info(f"Saving params for {new_conn_name}: Type={p['type']}, Host={p['host']}, DB={p['name']}")
                success = save_connection(new_conn_name, p['type'], p['host'], p['port'], p['user'], p['pass'], p['name'])
                if success:
                    st.success(f"Connection '{new_conn_name}' saved!")
                    logger.info(f"Connection '{new_conn_name}' successfully saved and confirmed to UI.")
                    st.rerun()
                else:
                    st.error("Failed to save connection. Check app.log for details.")
            else:
                st.warning("Please enter a name.")

    st.divider()
    model_name = st.selectbox("Ollama Model", ["gemma4", "llama3.1", "llama3.2", "qwen2.5-coder"], index=0)

# --- Logic: Initialize Agent ---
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
            logger.info("Initializing DatabaseAgent...")
            st.session_state.agent = DatabaseAgent(llm, tools, wiki_context=wiki_context)
            st.session_state.wiki = wiki_context
            st.session_state.messages = []
            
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

# --- Wiki Explorer (Optional) ---
if "wiki" in st.session_state:
    with st.expander("View Database Structure (ER Diagram & Wiki)"):
        tab1, tab2 = st.tabs(["📊 ER Diagram", "📝 Detailed Wiki"])
        
        with tab1:
            # Extract Mermaid block from the wiki string
            wiki_text = st.session_state.wiki
            if "```mermaid" in wiki_text:
                mermaid_code = wiki_text.split("```mermaid")[1].split("```")[0].strip()
                render_mermaid(mermaid_code)
            else:
                st.info("No ER diagram data available for this database.")
        
        with tab2:
            st.markdown(st.session_state.wiki)
