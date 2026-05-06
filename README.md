# Credit Database AI

An LLM-powered tool to query database details using natural language and reasoning, running entirely on local infrastructure.

## 🚀 Features
- **Natural Language to SQL:** Query your database without writing a single line of code.
- **Local Reasoning:** Powered by Ollama and Gemma 4 for privacy and performance.
- **Multi-Database Support:** Works with PostgreSQL and SQLite.
- **Automated Schema Wiki:** Generates a comprehensive map of your database for better LLM context.
- **Interactive Web UI:** Built with Streamlit for a seamless experience.

## 🛠️ Prerequisites
- Python 3.10+
- [Ollama](https://ollama.com/) installed and running.
- (Optional) PostgreSQL server.

## ⚙️ Setup

### 1. Install Ollama & Pull Models
Ensure Ollama is installed, then pull the required model:
```bash
ollama pull gemma4
```

### 2. Clone and Install Dependencies
```bash
git clone <repo-url>
cd credit-database-ai
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## 🖥️ Usage

For detailed connection instructions, please refer to the [User Manual](./docs/USER_MANUAL.md).

Run the Streamlit application:
```bash
streamlit run src/app.py
```

1. **Connect:** Use the sidebar to enter your database credentials.
2. **Initialize:** Click "Connect & Initialize Wiki" to prepare the agent.
3. **Query:** Start chatting with your data!

## 🏗️ Architecture
- **Database Layer:** Decoupled interfaces for SQLite and PostgreSQL.
- **Tooling:** LangChain tools for schema exploration and SQL execution.
- **Orchestration:** Custom `DatabaseAgent` using modular agentic reasoning.
- **Memory:** `WikiManager` for persistent schema context.

## 📜 Journal
Track the development progress in [docs/journey/](./docs/journey/).
