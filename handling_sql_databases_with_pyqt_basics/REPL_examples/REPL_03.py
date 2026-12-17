# ===============================================================
# https://realpython.com
# Tutorial: Handling SQL Databases With PyQt: The Basics
# Author: Leodanis Pozo Ramos (12/14/2026)
# Coded by: Jose "Joe" Ruiz (12/2026)
# REPL_03.py - Opening a Database Connection
# ===============================================================

# Import modules
import sys
from pathlib import Path
from PyQt6.QtCore import QCoreApplication
from PyQt6.QtSql import QSqlDatabase

# Point to the main project root (one level above REPL_examples/)
ROOT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = ROOT_DIR / "contacts.sqlite"

app = QCoreApplication(sys.argv)

# Check available SQL drivers in your PyQt6 installation
print(f"available drivers: {QSqlDatabase.drivers()}")

# 1. Create and open the default connection
con = QSqlDatabase.addDatabase("QSQLITE")
con.setDatabaseName(str(DB_PATH))

# Open the connection with error handling (standard real-world pattern)
if not con.open():
    print(f"Unable to connect to the database: {con.lastError().text()}")
    sys.exit(1)

print(f"Connection open: {con.isOpen()}")
print(f"Database created at: {DB_PATH}")

