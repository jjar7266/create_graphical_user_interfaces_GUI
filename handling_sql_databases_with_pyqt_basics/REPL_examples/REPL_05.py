# ===============================================================
# https://realpython.com
# Tutorial: Handling SQL Databases With PyQt: The Basics
# Author: Leodanis Pozo Ramos (12/14/2026)
# Coded by: Jose "Joe" Ruiz (12/2026)
# REPL_05.py - Closing & Removing Connections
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

# Create and open the default connection
con = QSqlDatabase.addDatabase("QSQLITE")
con.setDatabaseName(str(DB_PATH))

print("--- Opening & Closing the Connection ---")
print(f"con.open():   {con.open()}")
print(f"con.isOpen(): {con.isOpen()}")

# Close the connection (free resources, but keeps connection registered)
con.close()
print(f"con.isOpen() after close(): {con.isOpen()}")

print("\n--- Removing the Database Connection ---")
# Connection is closed, yet still registered in connectionNames()
print(f"Active connection names before removal: {QSqlDatabase.connectionNames()}")

# Remove the default connection completely
default_name = QSqlDatabase.database().connectionName()
del con # Drop local reference first to avoid Qt's "still in use" warning
QSqlDatabase.removeDatabase(default_name)

print(f"Active connection names after removal: {QSqlDatabase.connectionNames()}")

