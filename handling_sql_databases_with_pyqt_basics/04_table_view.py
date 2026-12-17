# ===============================================================
# https://realpython.com
# Tutorial: Handling SQL Databases With PyQt: The Basics
# Author: Leodanis Pozo Ramos (12/14/2026)
# Coded by: Jose "Joe" Ruiz (12/2026)
# 04_table_view.py - Live-Editing Contacts with QTableView & QSqlTableModel
# ===============================================================

# Import modules
import sys
from pathlib import Path
from PyQt6.QtCore import Qt
from PyQt6.QtSql import QSqlDatabase, QSqlTableModel
from PyQt6.QtWidgets import (
    QApplication,
    QMainWindow,
    QMessageBox,
    QTableView,
)

# Resolve the project root directory so contacts.sqlite stays in this folder
ROOT_DIR = Path(__file__).resolve().parent
DB_PATH = ROOT_DIR / "contacts.sqlite"


class Contacts(QMainWindow):
    """
    Main application window using QTableView + QSqlTableModel for live DB edits.
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("QTableView Example")
        self.resize(620, 250)

        # 1. Set up the SQL table model (connects directly to the 'contacts' table)
        self.model = QSqlTableModel(self)
        self.model.setTable("contacts")

        # Save edits straight to SQLite as soon as you press Enter or leave a cell
        self.model.setEditStrategy(QSqlTableModel.EditStrategy.OnFieldChange)

        # Set user-friendly column headers
        self.model.setHeaderData(0, Qt.Orientation.Horizontal, "ID")
        self.model.setHeaderData(1, Qt.Orientation.Horizontal, "Name")
        self.model.setHeaderData(2, Qt.Orientation.Horizontal, "Job")
        self.model.setHeaderData(3, Qt.Orientation.Horizontal, "Email")

        # Populate the model with data from the 'contacts' table
        self.model.select()

        # 2. Set up the view and bind it to the model
        self.view = QTableView()
        self.view.setModel(self.model)

        # Auto-fit column widths while keeping column dividers manually resizable
        self.view.resizeColumnsToContents()
        self.setCentralWidget(self.view)


def create_connection() -> bool:
    """
    Register and open the default SQLite database connection.
    """
    con = QSqlDatabase.addDatabase("QSQLITE")
    con.setDatabaseName(str(DB_PATH))

    if not con.open():
        QMessageBox.critical(
            None,
            "QTableView Example - Error!",
            f"Database Error: {con.lastError().databaseText()}",
        )
        return False
    return True


def main() -> None:
    # Initialize QApplication first (required in PyQt6 before QSqlDatabase)
    app = QApplication(sys.argv)

    if not create_connection():
        sys.exit(1)

    win = Contacts()
    win.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
    
