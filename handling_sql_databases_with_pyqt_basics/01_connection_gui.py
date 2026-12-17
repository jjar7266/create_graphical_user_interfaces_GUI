# ===============================================================
# https://realpython.com
# Tutorial: Handling SQL Databases With PyQt: The Basics
# Author: Leodanis Pozo Ramos (12/14/2026)
# Coded by: Jose "Joe" Ruiz (12/2026)
# 01_connection_gui.py - GUI Connection & Error Handling
# ===============================================================

# Import modules
import sys
from pathlib import Path
from PyQt6.QtSql import QSqlDatabase
from PyQt6.QtWidgets import QApplication, QLabel, QMessageBox

# Define project root path (change to an invalid path like
# "z:/invalid/contacts.sqlite" # to test the error dialog)
ROOT_DIR = Path(__file__).resolve().parent
DB_PATH = ROOT_DIR / "contacts.sqlite"

# 1. Create the application FIRST (required in PyQt6 before QSqlDatabase)
app = QApplication(sys.argv)

# 2. Create the database connection
con = QSqlDatabase.addDatabase("QSQLITE")
con.setDatabaseName(str(DB_PATH))

# 3. Try to open the connection and handle possible errors
if not con.open():
    QMessageBox.critical(
        None,
        "App Name - Error!",
        f"Database Error: {con.lastError().databaseText()}",
    )
    sys.exit(1)

# 4. Create the application's window
win = QLabel("Connection Successfully Opened!")
win.setWindowTitle("App Name")
win.resize(250, 100)
win.show()

sys.exit(app.exec())

