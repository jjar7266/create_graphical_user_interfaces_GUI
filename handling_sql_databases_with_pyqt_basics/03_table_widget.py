# ===============================================================
# https://realpython.com
# Tutorial: Handling SQL Databases With PyQt: The Basics
# Author: Leodanis Pozo Ramos (12/14/2026)
# Coded by: Jose "Joe" Ruiz (12/2026)
# 03_table_widget.py - Displaying Contacts with QTableWidget
# ===============================================================

# Import modules
import sys
from pathlib import Path
from PyQt6.QtSql import QSqlDatabase, QSqlQuery
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QMessageBox,
    QTableWidget,
    QTableWidgetItem,
)

# Resolve the project root directory so contacts.sqlite is always found
# in the same folder as this script, regardless of where it is launched from
ROOT_DIR = Path(__file__).resolve().parent
DB_PATH = ROOT_DIR / "contacts.sqlite"


class Contacts(QMainWindow):
    """Main application window displaying contacts inside a QTableWidget."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("QTableWidget Example")
        self.resize(620, 250)

        # Create the table widget and configure its 4 column headers
        self.view = QTableWidget()
        self.view.setColumnCount(4)
        self.view.setHorizontalHeaderLabels(["ID", "Name", "Job", "Email"])

        # Fetch all contact records from the SQLite database
        query = QSqlQuery("SELECT id, name, job, email FROM contacts")

        # Loop through each database row returned by the query
        while query.next():
            # Get the current row count to use as the index for the new row
            rows = self.view.rowCount()
            # Append one new blank row to the bottom of the table
            self.view.setRowCount(rows + 1)

            # Populate each cell in the new row using QTableWidgetItem.
            # Note: id (column 0) is an integer in SQLite, so str() is required.
            self.view.setItem(rows, 0, QTableWidgetItem(str(query.value(0))))
            self.view.setItem(rows, 1, QTableWidgetItem(query.value(1)))
            self.view.setItem(rows, 2, QTableWidgetItem(query.value(2)))
            self.view.setItem(rows, 3, QTableWidgetItem(query.value(3)))

        # Auto-fit column widths while keeping column dividers manually resizable
        self.view.resizeColumnsToContents()

        # Place the table widget as the main content area of the window
        self.setCentralWidget(self.view)


def create_connection() -> bool:
    """Register and open the default SQLite database connection."""
    con = QSqlDatabase.addDatabase("QSQLITE")
    con.setDatabaseName(str(DB_PATH))

    # Show an error dialog and abort if the database cannot be opened
    if not con.open():
        QMessageBox.critical(
            None,
            "QTableWidget Example - Error!",
            f"Database Error: {con.lastError().databaseText()}",
        )
        return False
    return True


def main() -> None:
    # Initialize QApplication first (required in PyQt6 before QSqlDatabase)
    app = QApplication(sys.argv)

    # Exit cleanly if the database connection fails
    if not create_connection():
        sys.exit(1)

    # Instantiate and display the main contacts window
    win = Contacts()
    win.show()

    # Start the Qt event loop
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
