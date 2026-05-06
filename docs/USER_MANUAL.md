# User Manual: Connecting Your Database

This guide explains how to connect your database to the Credit Database AI using both the Web Interface and the CLI.

## 🗄️ Supported Databases
- **MySQL** (via `pymysql`)
- **PostgreSQL** (via `psycopg2`)
- **SQLite** (Local file-based)

---

## 🌐 1. Using the Streamlit Web Interface (Recommended)

The Web Interface provides the most intuitive way to manage connections and visualize the Database Wiki.

### Steps to Connect:
1.  **Launch the App:** Run `streamlit run src/app.py` in your terminal.
2.  **Open Sidebar:** Navigate to the "Database Connection" section on the left.
3.  **Select Connection:**
    *   Choose **"New Connection"** to enter details manually.
    *   Or, select a **Saved Connection** from the dropdown to auto-fill your credentials.
4.  **Enter Credentials:**
    *   **Host:** The IP address or hostname (e.g., `127.0.0.1`).
    *   **Port:** The database port (e.g., `10001` for your specific MySQL setup, or `3306` default).
    *   **Username:** Your database user (e.g., `adaptive_3nbwmuz8`).
    *   **Password:** Your database password.
    *   **Database Name:** The specific database schema you want the AI to index (e.g., `mysql`).
5.  **Initialize:** Click **"Connect & Initialize Wiki"**.
6.  **Save for Future Use:** Once connected successfully, a **"Save This Connection"** section will appear in the sidebar. Enter a custom name and click "Save" to remember these details securely.

### Visualizing Your Database:
Once connected, scroll down to the **"View Database Structure"** section:
- **📊 ER Diagram:** View a visual map of your tables, columns, and their relationships. Use the zoom/scroll features to navigate complex schemas.
- **📝 Detailed Wiki:** Read the full text-based technical documentation of every table and constraint.

---

## 💻 2. Using the CLI

For developers or automated environments, you can configure the connection via environment variables.

### Environment Setup:
Create or update your `.env` file in the project root with the following variables:

```bash
# Example MySQL Configuration
DB_TYPE=mysql
DB_HOST=127.0.0.1
DB_PORT=10001
DB_USER=adaptive_3nbwmuz8
DB_PASSWORD='your_password_here'
DB_NAME=mysql

# LLM Configuration
MODEL_NAME=gemma4
```

### Running the CLI:
After setting the environment variables, run:
```bash
python3 src/main.py
```

---

## ⚠️ Important Considerations

### Security & Privacy
- **Local Storage:** Saved connections are stored in `connections.json` in the project root.
- **Git Protection:** The `connections.json` file is automatically ignored by Git to prevent accidental leaks of your database passwords.
- **Masked Logs:** System logs (`app.log`) always mask your passwords.

### One Database at a Time
The agent connects to **one specific database schema** at a time. To query a different database on the same host, simply update the `Database Name` and re-initialize.

### Permissions
Ensure your database user has `SELECT` permissions on your tables and the `information_schema` (required for relationship discovery).
