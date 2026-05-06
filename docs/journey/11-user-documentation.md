# Journey Entry 11: User Documentation

## Context
As the project added support for multiple database types (SQLite, MySQL, PostgreSQL) and custom ports, providing clear connection instructions became necessary for end-users.

## Implementation Details
1.  **User Manual:** Created `docs/USER_MANUAL.md` to provide step-by-step instructions for both the Streamlit UI and the CLI.
2.  **Specific Examples:** Included a MySQL example based on common user configurations (custom port `10001`).
3.  **Educational Context:** Added notes about the "one database at a time" limitation and the necessity of `information_schema` permissions.
4.  **README Update:** Linked the new manual from the main `README.md` for better discoverability.

## Validation
- [x] Verified `docs/USER_MANUAL.md` content accuracy.
- [x] Verified Markdown links in `README.md`.
