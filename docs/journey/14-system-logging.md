# Journey Entry 14: System-Wide Logging & Observability

## Context
As the application grew in complexity, debugging connection issues, agent reasoning failures, and query errors became difficult. A centralized logging system was required to provide developers with a clear "paper trail" of the application's state and actions.

## Implementation Details

### 1. Centralized Logger (`src/utils/logger.py`)
- Implemented a standard Python `logging` configuration.
- **Console Logging (INFO):** Provides real-time feedback in the terminal.
- **File Logging (DEBUG):** Persists detailed logs to `app.log` with a 10MB rotating policy (keeps up to 5 old log files).
- **Format:** `%(asctime)s - %(name)s - %(levelname)s - [%(filename)s:%(lineno)d] - %(message)s`

### 2. Database Layer Instrumentation
- **Connection Tracking:** Logs every connection attempt (Postgres, MySQL, SQLite).
- **Security:** Connection strings are logged with passwords masked.
- **Query Monitoring:** Every SQL query executed by the agent is logged, along with the result count.

### 3. Agent & Tool Instrumentation
- **Reasoning Loop:** Logs user prompts, agent thoughts, and final responses.
- **Tool Execution:** Logs when a tool is called, with what arguments, and its success/failure status.
- **Wiki Management:** Logs progress and errors during schema indexing.

### 4. UI & Entry Point Logs
- Logs application startup, environment configuration (masked), and initialization milestones in both `main.py` and `app.py`.

## Validation
- [x] Verified `app.log` is created and populated with debug-level data.
- [x] Verified console shows high-level information without being overwhelming.
- [x] Verified that sensitive database passwords are NOT leaked in the logs.
