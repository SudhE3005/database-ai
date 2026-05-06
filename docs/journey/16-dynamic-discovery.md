# Journey Entry 16: Dynamic Table Discovery

## Context
A failure was observed where the agent couldn't find a table named 'transactions' because the actual table was named `CreateLoanPendingReq_transactions`. The agent hallucinated a tool and gave up.

## Implementation Details

### 1. New Tool: `search_tables`
Added a fuzzy-search tool that allows the LLM to search for table names containing a keyword. This bridges the gap between natural language (casual terms) and strict database naming conventions.

### 2. DISCOVER vs EXPLORE
Updated the system prompt to prioritize a **DISCOVER** phase. The agent is now explicitly told to search for table names if an exact match isn't found in its initial context.

### 3. Hallucination Recovery
Added specific instructions for the agent to recover from hallucinated tool names by reading the "available tools" list provided in the error message.

## Validation
- [x] Verified `search_tables` correctly identifies partial matches.
- [x] Verified the agent prompt now includes a clear fallback path for "missing" tables.
