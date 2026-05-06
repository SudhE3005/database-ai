# 🤖 Credit Database AI

An LLM-powered SQL agent that transforms natural language into actionable insights. This tool runs entirely on local infrastructure, providing a secure and private way to query and visualize your database schemas using advanced agentic reasoning.

## 🚀 Key Features

- **Deep Reasoning Engine:** Watch the agent plan, think, and explore your schema in real-time through a dedicated reasoning UI.
- **Self-Correcting SQL:** The agent automatically detects SQL syntax errors, analyzes them, and retries the query to find the correct result.
- **Visual ER Diagrams:** Automatically generates interactive Mermaid.js Entity-Relationship diagrams to visualize your database architecture.
- **Safety Guardrails:** Built-in protection against destructive commands (`DROP`, `DELETE`, `TRUNCATE`, etc.) to ensure your data remains safe.
- **Multi-Database Support:** Seamlessly connect to **MySQL**, **PostgreSQL**, and **SQLite**.
- **Secure Connection Manager:** Save and manage multiple database connections locally with encrypted-style masking in logs.
- **Dynamic Table Discovery:** Fuzzy search and relationship discovery tools help the agent navigate complex databases even when you don't know the exact table names.

## 🛠️ Prerequisites

- **Python:** 3.10+
- **[Ollama](https://ollama.com/):** Installed and running locally.
- **Database:** Access to a MySQL, PostgreSQL, or SQLite database.

## ⚙️ Setup

### 1. Install Dependencies
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Pull Ollama Model
```bash
ollama pull llama3.1  # Recommended for reasoning
```

### 3. (Optional) Initialize Sample Data
To test with the included SQLite sample database:
```bash
python3 tests/test_db_setup.py
```

## 🖥️ Usage

For detailed instructions on connections and features, see the **[User Manual](./docs/USER_MANUAL.md)**.

### Launch the Web Interface
```bash
streamlit run src/app.py
```

1. **Connect:** Use the sidebar to select a saved connection or enter new credentials.
2. **Initialize:** Click "Connect & Initialize Wiki" to generate the schema map and ER diagram.
3. **Analyze:** Ask questions like *"Show me the last 5 transactions"* or *"Which tables reference the users table?"*

## 🏗️ Architecture

- **Orchestration:** LangGraph-powered reasoning loop with real-time event streaming.
- **Memory Layer:** `WikiManager` generates a persistent semantic map of the database in `data/wiki/`.
- **Tools:** Specialized SQL toolset including fuzzy table search and relationship mapping.
- **Observability:** Centralized logging in `app.log` for debugging and audit trails.

## 🛡️ Privacy & Security

- **Local-First:** All data stays on your machine. No queries or schemas are sent to third-party APIs.
- **Data Isolation:** The `data/` directory and `connections.json` are git-ignored to prevent accidental leaks.
- **Read-Only by Default:** The agent is programmatically restricted to `SELECT` operations.

## 📜 Journal
Follow the project's evolution in **[docs/journey/](./docs/journey/)**.
