# -----------------------------------------------------------------------------
# File: REPL_01.py
# Project: Build a Contact Book With Python, PyQt, and SQLite
# Author: Jose "Joe" Ruiz
# Tutorial Credit: Leodanis Pozo Ramos (Real Python)
# Date: December 22, 2026
# -----------------------------------------------------------------------------

"""Standalone script to test the SQLite connection and seed sample contacts."""

# Standard library import used to exit cleanly if the database connection fails
import sys

# Import Qt SQL classes from PyQt6 (updated from PyQt5 in the tutorial)
from PyQt6.QtSql import QSqlDatabase, QSqlQuery

# Import QApplication because QMessageBox inside createConnection() requires an app instance
from PyQt6.QtWidgets import QApplication

# Import our custom database connection helper from the rpcontacts package
from rpcontacts.database import createConnection


def main():
    """Create the database, insert sameple contacts, and verify the records."""
    # Initialize QApplication in case createConnection() needs to display a QMessageBox error
    app = QApplication(sys.argv)

    # 1. Create and open contacts.sqlite and ensure the 'contacts' table exists
    if not createConnection("contacts.sqlite"):
        sys.exit(1)

    # 2. Retrieve the default database connection and print its tables to verify
    db = QSqlDatabase.database()
    print("Tables in database:", db.tables())

    # 3. Prepare a parameterized SQL INSERT statement using '?' placeholders
    insertDataQuery =QSqlQuery()
    insertDataQuery.prepare(
        """
        INSERT INTO contacts (
            name,
            job,
            email
        )
        VALUES (?, ?, ?)
        """
    )

    # 4. Define the tutorial's sample contact records
    data = [
        ("Linda", "Technical Lead", "linda@example.com"),
        ("Joe", "Senior Web Developer", "joe@example.com"),
        ("Lara", "Project Manager", "lara@example.com"),
        ("David", "Data Analyst", "david@example.com"),
        ("Jane", "Senior Python Developer", "jane@example.com"),
    ]

    # 5. Bind each tuple's values to the placeholders and execute the query
    for name, job, email in data:
        insertDataQuery.addBindValue(name)
        insertDataQuery.addBindValue(job)
        insertDataQuery.addBindValue(email)
        insertDataQuery.exec()

    # 6. Query all rows from 'contacts' and print each column by index
    print("\nInserted contacts:")
    query = QSqlQuery()
    query.exec("Select name, job, email From contacts")
    while query.next():
        print(query.value(0), query.value(1), query.value(2))


if __name__ == "__main__":
    main()
    
