# Journey Entry 08: Module Path Resolution

## Context
When running the Streamlit application using `streamlit run src/app.py` from the project root, a `ModuleNotFoundError: No module named 'src'` was encountered. This occurred because Python's module resolution path for the script did not include the project root, making absolute imports starting with `src.` fail.

## Brainstorming & Industry Standards
1. **PYTHONPATH Environment Variable:** Requiring users to run `PYTHONPATH=. streamlit run src/app.py`. This is industry standard but can be cumbersome for end-users.
2. **Relative Imports:** Changing all imports to be relative (e.g., `from .database.postgres import ...`). However, this is often problematic in scripts run directly (like Streamlit apps) and can lead to `ImportError: attempted relative import with no known parent package`.
3. **Dynamic sys.path Adjustment:** Adding the project root to `sys.path` dynamically at the start of entry point scripts. This is a common and robust pattern for applications with a `src/` layout that aren't yet packaged/installed.

## Implementation Details
We chose **Option 3** for its robustness and ease of use.

The following code was added to `src/app.py` and `src/main.py`:
```python
import sys
from pathlib import Path

# Add the project root to sys.path
sys.path.append(str(Path(__file__).parent.parent))
```

This ensures that the `src` directory is discoverable as a package regardless of whether the user runs the script from the root or from within the `src` directory.

## Validation
- [x] Modified `src/app.py`
- [x] Modified `src/main.py`
- [x] Verified that absolute imports remain consistent with the modular architecture.
