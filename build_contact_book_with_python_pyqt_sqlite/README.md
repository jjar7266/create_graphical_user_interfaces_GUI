# Build a Contact Book With Python, PyQt, and SQLite

Desktop contact book application built with Python, **PyQt6**, and **SQLite**, following the Real Python tutorial
*Build a Contact Book With Python, PyQt, and SQLite*
by Leodanis Pozo Ramos (updated from PyQt5 to PyQt6 scoped enums).

## Features

- **SQLite Persistence:** Automatically initializes `contacts.sqlite` and creates the `contacts` table (`id`, `name`, `job`, `email`) on startup.
- **Live Inline Editing:** Displays records in a `QTableView` backed by `QSqlTableModel` (`EditStrategy.OnFieldChange`) so cell edits save immediately to SQLite.
- **Add Contacts:** Modal `AddDialog` with field validation to add new contacts.
- **Delete & Clear All:** Confirmation dialogs (`QMessageBox.StandardButton`) for single-row deletion and batch table clearing.

## Setup & Running (Windows / PowerShell + uv)

1. Create and activate the virtual environment:

       uv venv
       .venv\Scripts\Activate.ps1

2. Install PyQt6 and type stubs:

       uv pip install PyQt6 PyQt6-stubs

3. Run the application:

       uv run python rpcontacts.py

## VS Code / Pylance Troubleshooting

- **Red squiggles on PyQt6 signals or `QtSql` classes:** Installing `PyQt6-stubs` resolves incomplete type hints in PyQt6's built-in `.pyi` stubs across the workspace without needing `# type: ignore`.
- **Red squiggles on `self.centralWidget` or `self.layout`:** `QMainWindow` and `QDialog` already define built-in `.centralWidget()` and `.layout()` methods. Name attributes `self.central_widget`, `self.main_layout`, and `self.dialog_layout` (snake_case) to avoid colliding with inherited Qt methods.

## Project Structure

- `rpcontacts.py` - Application entry point
- `rpcontacts/` - Main application package
  - `__init__.py` - Package initialization and version metadata
  - `database.py` - SQLite connection setup and `contacts` table schema creation
  - `main.py` - Application loop (`QApplication`), database initialization, and main window launch
  - `model.py` - `ContactsModel` wrapper around `QSqlTableModel` for CRUD operations
  - `views.py` - `Window` main GUI (`QTableView`, action buttons) and `AddDialog` modal form
- `save_point.md` - Local learning progress and session notes (excluded from Git tracking)

## Tutorial Progress

- [x] Step 1: Creating the Contact Book's Skeleton App With PyQt
- [x] Step 2: Building the Contact Book's GUI With Python
- [x] Step 3: Setting Up the Contact Book's Database
- [x] Step 4: Displaying and Updating Existing Contacts
- [x] Step 5: Creating New Contacts
- [x] Step 6: Deleting Existing Contacts

## Planned Enhancements (Phase 2 TODO)

- [ ] **Undo Delete & Clear All:** Restore recently deleted contacts or a cleared table via an in-memory undo stack (`Undo` button + `Ctrl+Z` shortcut).
- [ ] **Search & Filter:** Filter contacts live by Name, Job, or Email.
- [ ] **Additional Contact Fields:** Support phone numbers, websites, social handles, and contact categories.
- [ ] **Backup & Export:** Copy `contacts.sqlite` or export contacts to `.csv`.
