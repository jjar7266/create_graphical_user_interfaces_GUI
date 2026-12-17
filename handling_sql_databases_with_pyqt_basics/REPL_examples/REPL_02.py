# ===============================================================
# https://realpython.com
# Tutorial: Handling SQL Databases With PyQt: The Basics
# Author: Leodanis Pozo Ramos (12/14/2026)
# Coded by: Jose "Joe" Ruiz (12/2026)
# REPL_02.py - Named & Multiple Connections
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

# First named connection
con1 = QSqlDatabase.addDatabase("QSQLITE", "con1")
con1.setDatabaseName(str(DB_PATH))

# Second named connection
con2 = QSqlDatabase.addDatabase("QSQLITE", "con2")
con2.setDatabaseName(str(DB_PATH))

print("--- Created Connections ---")
print(f"con1: {con1}")
print(f"con2: {con2}")
print(f"con1 databaseName: {con1.databaseName()}")
print(f"con2 databaseName: {con2.databaseName()}")
print(f"con1 connectionName: {con1.connectionName()}")
print(f"con2 connectionName: {con2.connectionName()}")

# Retrieve a named connection later without opening it yet
db = QSqlDatabase.database("con1", open=False)

print("\n--- Retrieved 'con1' via .database() ---")
print(f"db databaseName: {db.databaseName()}")
print(f"db connectionName: {db.connectionName()}")

