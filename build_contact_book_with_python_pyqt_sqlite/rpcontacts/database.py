# -----------------------------------------------------------------------------
# File: rpcontacts/database.py
# Project: Build a Contact Book With Python, PyQt, and SQLite
# Author: Jose "Joe" Ruiz
# Tutorial Credit: Leodanis Pozo Ramos (Real Python)
# Date: December 22, 2026
# -----------------------------------------------------------------------------

"""This module provides a database connection."""

# Import QMessageBox to display a pop-up warning dialog if the database fails to open
from PyQt6.QtWidgets import QMessageBox

# Import QSqlDatabase to manage the SQLite connection and QSqlQuery to run SQL statements
from PyQt6.QtSql import QSqlDatabase, QSqlQuery


def _createContactsTable():
    """
    Instantiate a QSqlQuery object bound to the active default database connection
    """
    createTableQuery = QSqlQuery()

    # Execute the SQL DDL statement to create the 'contacts' table if it doesn't already exist
    # Returns True is the SQL statement succeeds, or False if an error occurs
    return createTableQuery.exec(
        """
        CREATE TABLE IF NOT EXISTS contacts (
            id INTEGER PRIMARY KEY AUTOINCREMENT UNIQUE NOT NULL,
            name VARCHAR(40) NOT NULL,
            job VARCHAR(50),
            email VARCHAR(40) NOT NULL
        )
        """
    )


def createConnection(databaseName):
    """Create and open a database connection."""
    # Register a new database connection using Qt's built-in SQLite driver ("QSQLITE")
    connection = QSqlDatabase.addDatabase("QSQLITE")

    # Point the connection to the target SQLite file path (creates it if missing)
    connection.setDatabaseName(databaseName)

    # Attempt to open the database connection if it fails, notify the user and return False
    if not connection.open():
        QMessageBox.warning(
            None,
            "RP Contact",
            f"Database Error: {connection.lastError().text()}",
        )
        return False

    # Ensure the 'contacts' table exists before proceeding with any database operations
    _createContactsTable()

    # Return True to signal that the database connection is open and ready
    return True

