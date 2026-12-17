# ===============================================================
# https://realpython.com
# Tutorial: Handling SQL Databases With PyQt: The Basics
# Author: Leodanis Pozo Ramos (12/14/2026)
# Coded by: Jose "Joe" Ruiz (12/2026)
# REPL_01.py - Creating a Default Connection
# ===============================================================

# Import modules
import sys
from pathlib import Path
from PyQt6.QtCore import QCoreApplication
from PyQt6.QtSql import QSqlDatabase

# Define project root path so contacts.sqlite is created inside this folder
ROOT_DIR = Path(__file__).resolve().parent
DB_PATH  = ROOT_DIR / "contacts.sqlite"

app = QCoreApplication(sys.argv)

con = QSqlDatabase.addDatabase("QSQLITE")
con.setDatabaseName(str(DB_PATH))

print(f"Connection object: {con}")
print(f"Database name: {con.databaseName()}")
print(f"Connection name: {con.connectionName()}")


