# Handling SQL Databases With PyQt: The Basics

Code exercises and examples from the [Real Python](https://realpython.com) tutorial
**Handling SQL Databases With PyQt: The Basics** by **Leodanis Pozo Ramos**,
adapted for **PyQt6**.

## Project Structure

```text
handling_sql_databases_with_pyqt_the_basics/
├── utils/                  # Database connection helpers & path utilities
├── 01_connection_gui.py    # GUI app demonstrating QSqlDatabase & error dialogs
├── REPL_01.py              # Creating a default SQLite connection
├── REPL_02.py              # Handling and retrieving multiple named connections
├── REPL_03.py              # Checking SQL drivers and opening connections
├── .gitignore              # Git ignore rules (excludes .venv, *.sqlite, save_point.md)
└── README.md               # Project overview and setup instructions
```

## Setup & Running Scripts

1. Create and activate the virtual environment using `uv`:
   ```powershell
   uv venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Install **PyQt6**:
   ```powershell
   uv pip install pyqt6
   ```
3. Run any script from the project root:
   ```powershell
   python <script_name>.py
   ```

## Tutorial Outline

- [x] **Connecting PyQt to an SQL Database**
  - [x] Creating a Database Connection
  - [x] Handling Multiple Connections
  - [x] Using Different SQL Drivers
  - [x] Opening a Database Connection
- [ ] **Running SQL Queries With PyQt**
  - [ ] Executing Static SQL Queries
  - [ ] Executing Dynamic Queries: String Formatting
  - [ ] Executing Dynamic Queries: Placeholder Parameters
  - [ ] Navigating the Records in a Query
- [ ] **Closing and Removing Database Connections**
- [ ] **Displaying and Editing Data With PyQt**
  - [ ] Understanding PyQt's Model-View Architecture
  - [ ] Using Standard Widget Classes
  - [ ] Using View and Model Classes
- [ ] **Using SQL Databases in PyQt: Best Practices**

## Credits

- **Original Tutorial:** [Leodanis Pozo Ramos](https://realpython.com)
- **Coded by:** Jose "Joe" Ruiz (December 2026)
