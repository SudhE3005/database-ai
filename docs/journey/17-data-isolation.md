# Journey Entry 17: Data Isolation & Git Protection

## Context
As the project contains sensitive information (database schemas, connection details), it is critical to ensure this data is not accidentally pushed to public repositories.

## Implementation Details

### 1. New Directory Structure
- Created a `data/` directory at the project root to house all generated or sensitive runtime data.
- Created `data/wiki/` specifically for database schema documentation and ER diagrams.

### 2. Path Redirection
- Updated `WikiManager` to default its storage path to `data/wiki/db_wiki.md`.
- Updated `app.py` and `main.py` to utilize this new location.
- Moved any existing `docs/db_wiki.md` to the new location and removed the old version.

### 3. Git Exclusion
- Updated `.gitignore` to explicitly exclude the entire `data/` directory.
- This ensures that even if new types of temporary data are added later, they are protected by default.

## Validation
- [x] Verified `data/wiki/` is created upon wiki generation.
- [x] Verified `.gitignore` correctly blocks the `data/` folder.
- [x] Verified the app still correctly loads/displays the wiki from the new path.
