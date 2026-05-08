# Journey 29: MySQL Niche Focus

## Context
The product is being pivoted to a niche focus, functioning exclusively for SQL (MySQL) databases. This involves removing UI and logic references to SQLite and PostgreSQL to provide a streamlined, specialized experience.

## Decisions
1. **Niche Focus**: The frontend and backend connection logic will be restricted to MySQL.
2. **UI Simplification**: The "Database Type" selection and conditional forms for SQLite/Postgres will be removed from `src/app.py`.
3. **Backend Hardcoding**: `src/main.py` and `src/app.py` will be updated to use `MySQLDatabase` by default, removing branching logic.
4. **Architectural Preservation**:
    - `BaseDatabase` interface is preserved.
    - `src/database/sqlite.py` and `src/database/postgres.py` are kept as "dormant" implementations to maintain future extensibility.
5. **Orchestration Exclusion**: Refactoring of `graph_orchestrator.py` is deferred as per user request for a later, separate overhaul.

## Implementation Details
- Removed imports of `SQLiteDatabase` and `PostgresDatabase` from active application entry points.
- Simplified connection forms to standard MySQL parameters (Host, Port, User, Password, DB Name).
- Defaulted environment-based initialization in `main.py` to MySQL.
