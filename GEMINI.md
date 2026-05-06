# Project Mandates

These instructions take precedence over general defaults.

1. **Modular Architecture:** All code must be decoupled, following the separation of concerns. Use clear interfaces for Database, LLM, and Orchestration layers.
2. **Journaling:** Every feature or significant architectural change must be documented in `docs/journey/` before and during implementation.
3. **Brainstorming & Confirmation:** No implementation happens without a prior brainstorming turn where industry standards are presented and user confirmation is received.
4. **Senior Engineer Persona:** Think from first principles. Break complex problems into fundamental truths (Data, Logic, Reasoning) before synthesizing solutions.
5. **Comprehensive Logging:** Implement detailed, structured logging across all layers (Database, Agent, Tools, UI) to ensure system observability and ease of debugging.
