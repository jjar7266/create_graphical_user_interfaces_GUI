# Build a Contact Book With Python, PyQt, and SQLite

Practice project and code examples for the Real Python tutorial
*Build a Contact Book With Python, PyQt, and SQLite*
by Leodanis Pozo Ramos.

## Setup (Windows / PowerShell + uv)

1. Create and activate the virtual environment:

       uv venv
       .venv\Scripts\Activate.ps1

2. Install PyQt6 and type stubs:

       uv pip install PyQt6 PyQt6-stubs

## VS Code / Pylance Troubleshooting

- **Red squiggles on PyQt6 signals or `QtSql` classes:** Installing `PyQt6-stubs` resolves incomplete type hints in PyQt6's built-in `.pyi` stubs across the workspace without needing `# type: ignore`.
- **Red squiggles on `self.centralWidget`:** `QMainWindow` already defines a built-in `.centralWidget()` method. Name the attribute `self.central_widget` (snake_case) to avoid colliding with the inherited method.

## Project Structure

- `rpcontacts.py` - Application entry point
- `rpcontacts/` - Main package containing views, database connection, and data model modules
- `save_point.md` - Local learning progress and session notes (excluded from Git tracking)

## Progress

- [ ] Step 1: Creating the Contact Book's Skeleton App With PyQt
- [ ] Step 2: Building the Contact Book's GUI With Python
- [ ] Step 3: Setting Up the Contact Book's Database
- [ ] Step 4: Displaying and Updating Existing Contacts
- [ ] Step 5: Creating New Contacts
- [ ] Step 6: Deleting Existing Contacts
