# Journey Entry 13: Relational Discovery Optimization

## Context
Initial testing showed that the agent struggled with queries about table relationships (e.g., "show all tables referencing X"). Instead of using a systematic approach, it would sometimes give up or provide generic help text.

## Implementation Details

### 1. New Tool: `find_referencing_tables`
Added a specialized tool in `src/tools/db_tools.py`:
- It iterates through all tables in the database.
- It inspects each table's schema for `REFERENCES {target_table}` strings.
- This offloads the heavy lifting of scanning many schemas from the LLM's context to a programmatic tool.

### 2. Prompt Engineering
Updated the `DatabaseAgent` system prompt:
- Explicitly instructed the agent to use `find_referencing_tables` when relational questions are asked.
- Added a warning against guessing or manual scanning when a specialized tool is available.

### 3. Tool Description Improvements
Refined the descriptions of `get_schema` and `execute_query` to emphasize relationship discovery and schema verification.

## Validation
- [x] Verified `find_referencing_tables` correctly identifies foreign keys in test schemas.
- [x] Verified the agent can now choose this tool when prompted with relational questions.
