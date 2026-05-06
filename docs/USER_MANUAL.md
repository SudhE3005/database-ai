# User Manual: Credit Database AI

This manual provides a comprehensive guide on how to connect your data, interact with the AI agent, and utilize the advanced discovery and visualization features.

---

## 🗄️ 1. Connecting Your Database

The application supports **MySQL**, **PostgreSQL**, and **SQLite**. You can manage connections via the Sidebar.

### First-Time Connection
1.  **Select DB Type:** Choose your database engine.
2.  **Enter Credentials:** 
    *   **Host/Port:** Default ports are provided (3306 for MySQL, 5432 for Postgres).
    *   **User/Password:** Your database credentials.
    *   **Database Name:** The specific schema you want to query.
3.  **Connect & Initialize:** Click the button to start the discovery process. 
    *   *Note: This will scan your tables to build a "Wiki" and a visual "ER Diagram".*

### Managing Saved Connections
Once a connection is successful, you can save it:
-   Enter a custom name in the **"Save This Connection"** field.
-   In future sessions, use the **"Select Saved Connection"** dropdown to instantly auto-fill all credentials.
-   **Security:** Saved connections are stored locally in `connections.json` and are ignored by Git.

---

## 🧠 2. Interacting with the AI Agent

### The Reasoning Loop
When you ask a question, the agent follows a multi-step process visible in the **"Agent Reasoning & Tool Calls"** expander:
1.  **THINK:** The agent analyzes your request and plans which tables to check.
2.  **DISCOVER:** It uses tools like `search_tables` if it can't find an exact match for your terms.
3.  **EXECUTE:** It generates and runs a SQL query.
4.  **SELF-CORRECT:** If the query fails (e.g., due to a syntax error), the agent reads the error message and retries with a fix automatically.

### Prompting Tips
-   **Be Specific:** Instead of "Show data," try "Show the top 5 transactions from yesterday."
-   **Relational Questions:** Ask about connections, e.g., "Which tables reference the `business_entity` table?"
-   **Schema Discovery:** Ask "What information is available in the `customer` table?"

---

## 📊 3. Visualization & Documentation

Scroll down to the **"View Database Structure"** expander to see how the AI understands your data.

### ER Diagram Tab
-   Displays an interactive Mermaid.js diagram.
-   Shows tables as boxes with their column types.
-   Draws lines representing Foreign Key relationships.
-   *Tip: Large diagrams are rendered with a Left-to-Right layout for better clarity.*

### Detailed Wiki Tab
-   A Markdown-formatted technical document of your entire schema.
-   Includes column constraints, data types, and explicit Foreign Key definitions.
-   Stored locally in `data/wiki/db_wiki.md`.

---

## 🛡️ 4. Security & Safety

### Safety Guardrails
To prevent accidental data loss or unauthorized changes, the agent is programmatically blocked from executing destructive SQL commands.
-   **Forbidden Keywords:** `DROP`, `DELETE`, `TRUNCATE`, `UPDATE`, `INSERT`, `ALTER`, etc.
-   The system will only allow `SELECT` queries.

### Logging & Debugging
-   All activity (including the exact SQL generated) is logged to `app.log`.
-   If the agent is behaving unexpectedly, check `app.log` to see the internal tool outputs and reasoning.
-   **Password Protection:** Database passwords are automatically masked in all logs.

---

## ❓ Troubleshooting

-   **"Connection Failed":** Verify your database is accessible from your host and that the port is correct.
-   **"Mermaid Syntax Error":** This usually happens with very complex table names. Try re-initializing the wiki; the system includes aggressive sanitization to fix this.
-   **"Ollama Connection Error":** Ensure the Ollama service is running and you have pulled the model (`ollama pull llama3.1`).
