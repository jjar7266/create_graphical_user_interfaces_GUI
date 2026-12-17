# ===============================================================
# https://realpython.com
# Tutorial: Handling SQL Databases With PyQt: The Basics
# Author: Leodanis Pozo Ramos (12/14/2026)
# Coded by: Jose "Joe" Ruiz (12/2026)
# REPL_04.py - Navigating Records with QSqlQuery
# ===============================================================

# Import modules
import sys
from pathlib import Path
from PyQt6.QtCore import QCoreApplication
from PyQt6.QtSql import QSqlDatabase, QSqlQuery

# Point to the main project root (one level above REPL_examples/)
ROOT_DIR = Path(__file__).resolve().parent.parent
DB_PATH = ROOT_DIR / "contacts.sqlite"

app = QCoreApplication(sys.argv)

# Create and open the connection
con = QSqlDatabase.addDatabase("QSQLITE")
con.setDatabaseName(str(DB_PATH))

if not con.open():
    print(f"Database Error: {con.lastError().databaseText()}")
    sys.exit(1)

# Create and execute a SELECT query
query = QSqlQuery()
query.exec("SELECT name, job, email FROM contacts")

# Named indices for readability (0, 1, 2)
name, job, email = range(3)

print("--- Individual Record Navigation ---")
query.first()
print(f"First record name: {query.value(name)}")

query.next()
print(f"Next record job:   {query.value(job)}")

query.last()
print(f"Last record email: {query.value(email)}")

print("\n--- Forward Iteration with while query.next() ---")
query.exec()
while query.next():
    print(query.value(name), "|", query.value(job), "|", query.value(email))

print("\n--- Reverse Iteration with while query.previous() ---")
while query.previous():
    print(query.value(name), "|", query.value(job), "|", query.value(email))

print("\n--- Column Index Lookup & Finishing Query ---")
query.first()
name_idx = query.record().indexOf("name")
print(f"Index of 'name': {name_idx} -> Value: {query.value(name_idx)}")

query.finish()
print(f"Query still active: {query.isActive()}")
