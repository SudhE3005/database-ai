# Journey Entry 19: Interactive Database Visualization (Cytoscape.js)

## Context
While the Mermaid.js ER diagram provided a good overview, it lacked interactivity. For databases with many tables, the "cluster of dots" and "messy lines" made it difficult to navigate. Users requested zooming, panning, and the ability to highlight specific table pathways.

## Implementation Details

### 1. New Visualization Engine: Cytoscape.js
Transitioned from static Mermaid strings to **Cytoscape.js**, a professional-grade graph theory library. 
- **Zoom/Pan:** Users can now scroll to zoom and drag to pan within a fixed canvas.
- **Real Names:** Removed the `tb_` prefix hack. Cytoscape handles special characters and reserved keywords natively by separating data IDs from display labels.

### 2. Interactive Highlighting
Implemented a custom JS script within the Streamlit component:
- **Click to Focus:** Clicking a table (node) highlights it and all its direct neighbors (incoming/outgoing foreign keys).
- **Dimming:** All unrelated tables are faded out (reduced opacity), making the "pathways" immediately obvious.
- **Reset:** Clicking the background resets the view to show the entire database.

### 3. Automated Layout (Cose)
Used the "Compound Spring Embedder" (cose) layout. This algorithm treats edges like springs and nodes like magnets, naturally clustering related tables together and reducing long, messy lines.

## Validation
- [x] Verified that real table names are displayed correctly.
- [x] Verified smooth zoom and pan performance on large schemas.
- [x] Verified that clicking a node correctly highlights only the connected tables.
