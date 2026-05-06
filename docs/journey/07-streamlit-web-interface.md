# Project Journey: 07 - Streamlit Web Interface Integration

## Overview
Transitioned the project from a CLI-only tool to a full-stack web application using Streamlit. This enables a more accessible user experience for non-technical users while maintaining our modular backend.

## Design Decisions
- **Streamlit Choice:** Selected for its ability to handle Python-native state management and interactive UIs without a separate JS frontend.
- **Session Persistence:** Implemented logic to store the `DatabaseAgent` and `Wiki` in the browser session. This prevents re-generating the Wiki or re-connecting to the DB on every message.
- **Decoupled Input:** Separated the Database Connection configuration from the Chat Interface, allowing for dynamic connection switching.
- **Ollama Integration:** The web UI continues to point to the local Ollama instance, maintaining our privacy-first mandate.

## First Principles Breakdown
- **Problem:** Users need a way to provide dynamic credentials and interact with the AI visually.
- **Fundamental Truth:** A web app is a series of state changes triggered by user events.
- **Solution:** Map the Database Connection state to a "Locked" configuration, which then unlocks the "Chat" state.

## Next Steps
- Implement the `src/app.py` Streamlit entry point.
- Add support for PostgreSQL connections (as users will now provide host/port).
