# Handling SQL Databases With PyQt: The Basics

Code exercises and examples from the [Real Python](https://realpython.com) tutorial
**Handling SQL Databases With PyQt: The Basics** by **Leodanis Pozo Ramos**,
adapted for **PyQt6**.

## Project Structure

```text
handling_sql_databases_with_pyqt_basics/
├── REPL_examples/
│   ├── REPL_01.py          # Creating a default SQLite connection
│   ├── REPL_02.py          # Handling and retrieving multiple named connections
│   ├── REPL_03.py          # Checking SQL drivers and opening connections
│   ├── REPL_04.py          # Navigating query records (.next, .previous, .value)
│   └── REPL_05.py          # Closing and removing database connections
├── 01_connection_gui.py    # GUI app demonstrating QSqlDatabase & error dialogs
├── 02_queries.py           # Creating tables and inserting data with placeholders
├── 03_table_widget.py      # Displaying SQLite contacts in a QTableWidget GUI
├── 04_table_view.py        # Live database editing with QTableView & QSqlTableModel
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
- [x] **Running SQL Queries With PyQt**
  - [x] Executing Static SQL Queries
  - [x] Executing Dynamic Queries: String Formatting
  - [x] Executing Dynamic Queries: Placeholder Parameters
  - [x] Navigating the Records in a Query
- [x] **Closing and Removing Database Connections**
- [x] **Displaying and Editing Data With PyQt**
  - [x] Understanding PyQt's Model-View Architecture
  - [x] Using Standard Widget Classes
  - [x] Using View and Model Classes
- [x] **Using SQL Databases in PyQt: Best Practices**

## Credits

- **Original Tutorial:** [Leodanis Pozo Ramos](https://realpython.com)
- **Coded by:** Jose "Joe" Ruiz (December 2026)
