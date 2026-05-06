# Journey Entry 15: Safety Guardrails & Self-Correction

## Context
As the application moved closer to a production-ready state, two critical needs were identified:
1. **Security:** Prevent the AI from executing destructive commands (SQL Injection or accidental deletion).
2. **Robustness:** Ensure the AI can handle its own mistakes (e.g., syntax errors) without failing the user's request.

## Implementation Details

### 1. Safety Guardrails (`src/tools/db_tools.py`)
- Updated the `execute_query` tool to include a keyword filter.
- **Blocked Keywords:** `DROP`, `DELETE`, `TRUNCATE`, `UPDATE`, `INSERT`, `ALTER`, `CREATE`, `GRANT`, `REVOKE`.
- If any of these keywords are found (case-insensitive), the tool immediately returns a security error and logs a warning.

### 2. Self-Correction Loop (`src/agent/orchestrator.py`)
- Enhanced the `DatabaseAgent` system prompt with a dedicated **SELF-CORRECTION** step.
- Instructed the agent to treat tool errors as feedback rather than final failures.
- The agent is now encouraged to:
  - Read the SQL error message.
  - Reason about the fix (e.g., "I used the wrong column name, let me check the schema again").
  - Retry the execution with a corrected query.

## Validation
- [x] Verified that a query containing `DROP TABLE` is blocked by the tool.
- [x] Verified that the agent attempts to fix syntax errors when a database error is returned.
- [x] Logged all guardrail triggers and retry attempts in `app.log`.
