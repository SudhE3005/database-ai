# Journey Entry 23: Multi-Agent Specialization (LangGraph)

## Context
Performance benchmarks on local 7B-8B parameter models (Gemma 4, Qwen 2.5) showed that the single-agent architecture was prone to "Instruction Following Collapse." The model struggled to juggle discovery, SQL syntax, and multi-step reasoning simultaneously, often resulting in hallucinations or syntax errors.

## Implementation Details

### 1. LangGraph Orchestration
Transitioned from a probabilistic agent loop to a deterministic **State Graph**. The process is now divided into four distinct specialized nodes:
- **Researcher (Librarian):** Focuses purely on schema discovery using tools.
- **Architect (SQL Expert):** Translates research findings into SQL. No tools allowed, reducing hallucination.
- **Executor (Gatekeeper):** Runs the SQL and validates results.
- **Responder (Analyst):** Summarizes raw data into natural language.

### 2. Deterministic State Communication
Implemented an `AgentState` object (TypedDict) that acts as the source of truth between handoffs. This prevents context pollution by ensuring each specialist only sees the high-signal data it needs (e.g., the Architect only sees the final schema context, not the Librarian's tool-call history).

### 3. Structural Self-Correction
Integrated a conditional edge from the **Executor** back to the **Architect**. If a SQL error occurs, the error feedback is injected into the State, and the Architect is triggered for a targeted retry (up to 3 attempts).

## Impact on Local LLM Performance
- **Reduced Cognitive Load:** Each LLM call has a laser-focused goal.
- **Higher Accuracy:** Syntax errors decreased because the SQL generation prompt is no longer cluttered with discovery logs.
- **Reliability:** The deterministic flow prevents the agent from "forgetting" to check the schema or skipping discovery steps.

## Validation
- [x] Verified `GraphDatabaseAgent` replaces `DatabaseAgent` in both Streamlit and CLI.
- [x] Verified Researcher node correctly calls discovery tools.
- [x] Verified Architect node generates SQL from Researcher context.
- [x] Verified self-correction loop triggers on SQL syntax errors.
