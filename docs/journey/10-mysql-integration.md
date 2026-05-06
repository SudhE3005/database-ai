# Journey Entry 10: MySQL Integration

## Context
MySQL support was identified as a critical requirement for testing. The initial implementation only supported PostgreSQL and SQLite.

## Brainstorming & Industry Standards
1. **Direct Driver (mysql-connector-python):** Official driver but sometimes has complex installation on certain OSs.
2. **PyMySQL:** A pure-python MySQL client that is highly compatible with SQLAlchemy and easy to install via pip.
3. **SQLAlchemy Abstraction:** Since we already use SQLAlchemy for PostgreSQL and SQLite, implementing MySQL via SQLAlchemy ensures consistent behavior across the `list_tables`, `get_table_schema`, and `execute_query` methods.

## Implementation Details
We chose **Option 2 & 3** for consistency and ease of deployment.

### 1. Dependency Update
Added `pymysql` to `requirements.txt`.

### 2. Database Layer
Created `src/database/mysql.py` implementing the `BaseDatabase` interface. It uses the `mysql+pymysql://` connection string.

### 3. Streamlit UI
Updated `src/app.py` to:
- Include "MySQL" in the dropdown.
- Automatically switch default port to `3306` when MySQL is selected.
- Handle `MySQLDatabase` instantiation.

### 4. CLI Support
Updated `src/main.py` to support `DB_TYPE=mysql` and relevant environment variables (`DB_HOST`, `DB_PORT`, etc.).

## Validation
- [x] Created `src/database/mysql.py`.
- [x] Updated `requirements.txt`.
- [x] Updated `src/app.py` UI and logic.
- [x] Updated `src/main.py` for parity.
