# Project Journey: 04 - Agent Orchestration Layer

## Overview
Defined the orchestration logic using LangChain. This layer acts as the "connective tissue" between our Database Tooling and the yet-to-be-decided LLM.

## Design Decisions
- **LangChain `tool` Abstraction:** We wrapped the `SQLiteDatabase` methods into LangChain's `@tool` decorators. This provides the LLM with clear descriptions of what each tool does, which is critical for reasoning.
- **Provider-Agnostic Orchestrator:** The `DatabaseAgent` class accepts any `BaseChatModel` as an input. This satisfies our **Modular Architecture** mandate by allowing us to swap GPT-4 for Claude or a local model with a single line change.
- **System Prompting:** Established a "Senior Analyst" persona for the agent to ensure it thinks through the schema before attempting to write SQL.

## First Principles Breakdown
- **Problem:** How do we give the LLM "hands" to interact with our database?
- **Fundamental Truth:** An LLM interacts with external systems via *Function Calling* or *Prompt-Based Tool Use*.
- **Solution:** Provide the LLM with a structured list of available functions (Tools) and a loop (Agent) that allows it to observe the output of those functions.

## Next Steps
- Finalize the LLM Provider selection.
- Implement the main entry point to run queries.
