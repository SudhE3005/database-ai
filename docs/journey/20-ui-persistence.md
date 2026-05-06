# Journey Entry 20: Persistent Schema Overlay

## Context
As the chat history grows, the database structure (Wiki and ER Diagram) was being pushed out of view. Users needed a way to access this "ground truth" without it cluttering the screen permanently or requiring constant scrolling.

## Brainstorming & Decision
We evaluated three patterns:
1.  **The Intelligence Side-Car:** Dual-column layout.
2.  **The Schema Overlay (Toggle):** A switchable view that appears at the top.
3.  **The Dedicated View:** A full context switch between chat and map.

**Decision:** We chose the **Schema Overlay** because it provides a "heads-up display" feel. It allows the user to peek at the schema on demand and close it to focus on prompting, without losing chat context.

## Implementation Plan
1.  **Session State:** Introduce `st.session_state.show_map` to persist visibility.
2.  **UI Toggle:** Add a "🗺️ Toggle Database Map" button to the main interface.
3.  **Conditional Rendering:** Wrap the Cytoscape and Wiki logic in a conditional block that appears above the chat history but below the title.
4.  **UX Polish:** Ensure the map stays open during reasoning if the user toggled it on.
