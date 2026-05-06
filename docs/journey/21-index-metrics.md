# Journey Entry 21: Database Index & Storage Metrics

## Context
Users need deeper visibility into database performance and storage. Understanding which indexes exist and how much space they consume is critical for query optimization and resource management.

## Brainstorming & Design
We are adding a `get_index_metrics(table_name)` tool. 

### Engine-Specific Implementation:
- **PostgreSQL:** Query `pg_class`, `pg_index`, and `pg_attribute`.
- **MySQL:** Query `information_schema.statistics`.
- **SQLite:** Query `PRAGMA index_list`.

### UI Integration:
A new tab "📈 Storage & Indexes" will be added to the Schema Overlay to display this technical metadata without cluttering the main Wiki or Chat.

## Implementation Plan
1.  **Base Layer:** Add `get_index_info(table_name)` to `BaseDatabase`.
2.  **Implementation Layer:** Implement the specific SQL logic in `postgres.py`, `mysql.py`, and `sqlite.py`.
3.  **Tool Layer:** Create the `get_index_metrics` tool in `db_tools.py` with full documentation.
4.  **UI Layer:** Update `app.py` to display these metrics in the Schema Overlay.
