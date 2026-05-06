# Project Journey: 06 - Database Wiki Memory System

## Overview
Implemented a "Database Wiki" to serve as a high-level map for the LLM. This moves the system from pure "Runtime Discovery" to "Augmented Context."

## Design Decisions
- **Markdown Persistence:** Chose Markdown for the wiki format (`docs/db_wiki.md`). This allows for human-in-the-loop optimization where developers can add business logic notes that the LLM will pick up.
- **Automated Relationship Mapping:** The wiki generator explicitly maps Foreign Key relationships, reducing the reasoning steps required for the LLM to perform JOINs.
- **Lazy Loading Strategy:** While we generate the wiki on startup, we provide it to the agent as a structured context block to minimize redundant `get_schema` calls.

## First Principles Breakdown
- **Problem:** LLMs spend tokens and turns "discovering" a schema table-by-table.
- **Fundamental Truth:** A database's structure is a static graph (nodes=tables, edges=relationships).
- **Solution:** Provide a pre-calculated "Map" (The Wiki) at the start of the session so the LLM has immediate global awareness.

## Next Steps
- Implement the `WikiManager` class.
- Update the `DatabaseAgent` to utilize the Wiki context.
