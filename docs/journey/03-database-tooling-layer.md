# Project Journey: 03 - Database Tooling Layer (SQLite)

## Overview
Implemented the foundation for the "Tool-Based" interaction approach. By using a modular design, we've decoupled the database engine from the agentic reasoning logic.

## Design Decisions
- **Abstract Base Class (`BaseDatabase`):** Defined a contract that any future database (Postgres, Snowflake) must follow. This includes `get_schema`, `list_tables`, and `execute_query`.
- **SQLAlchemy Integration:** Leveraged SQLAlchemy for its reflection capabilities, which allows us to automatically "see" the database structure without manual mapping.
- **SQLite Choice:** Selected as the initial target for rapid prototyping and local development reproducibility.

## First Principles Breakdown
- **Problem:** How does an LLM "know" what's in a database?
- **Fundamental Truth:** The LLM requires a structured, text-based representation of the schema.
- **Solution:** A tool that reflects the database metadata into a prompt-friendly format (JSON/Markdown schema).

## Next Steps
- Implement the LLM Reasoning Layer (Agent Orchestrator).
- Define the specific Tools (functions) the LLM will call.
