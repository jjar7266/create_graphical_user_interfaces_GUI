# -----------------------------------------------------------------------------
# File: rpcontacts/model.py
# Project: Build a Contact Book With Python, PyQt, and SQLite
# Author: Jose "Joe" Ruiz
# Tutorial Credit: Leodanis Pozo Ramos (Real Python)
# Date: December 22, 2026
# -----------------------------------------------------------------------------

"""This module provides a model to manage the contacts table."""

# Import Qt namespace for scoped enums (updated from PyQt5 in the tutorial)
from PyQt6.QtCore import Qt

# Import QSqlTableModel to provide an editable data model for single SQL table
from PyQt6.QtSql import QSqlTableModel


class ContactsModel:
    """Data model wrapper for the contacts SQLite table."""

    def __init__(self):
        """Initializer."""
        # Create and store the configured QSqlTableModel instance on self.model
        self.model = self._createModel()

    @staticmethod
    def _createModel():
        """Create and set up the model."""
        # Instantiate a QSqlTableModel bound to the active default database connection
        tableModel = QSqlTableModel()

        # Bind this model to the 'contacts' table in SQLite
        tableModel.setTable("contacts")

        # Save cell edits directly to the database as soon as the user finishes editing a field
        # PyQt6 requires the full EditStrategy enum path
        tableModel.setEditStrategy(
            QSqlTableModel.EditStrategy.OnFieldChange
        )

        # Populate the model with all rows currently stored in the 'contacts' table
        tableModel.select()

        # Set user-friendly column header titles across the top horizontal header bar
        # PyQt6 requires the full Qt.Orientaton enum path
        headers = ("ID", "Name", "Job", "Email")
        for columnIndex, header in enumerate(headers):
            tableModel.setHeaderData(
                columnIndex, Qt.Orientation.Horizontal, header
            )

        return tableModel


    def addContact(self, data):
        """Add a contact to the database."""
        # Find the total number of existing rows (which also gives the index for the new row)
        rows = self.model.rowCount()

        # Insert 1 blank row at the end of the table model
        self.model.insertRows(rows, 1)

        # Populate columns 1 (Name), 2 (Job), and 3 (Email) in the newly added row
        # Note: column + 1 skips column 0 (ID), since SQLite auto-generates the primary key
        for column, field in enumerate(data):
            self.model.setData(self.model.index(rows, column + 1), field)

        # Commit all pending row changes to the SQLite database and reload the refreshed data
        self.model.submitAll()
        self.model.select()


    def deleteContact(self, row):
        """Remove a contact from the database."""
        # Remove the selected row index from the table model
        self.model.removeRow(row)

        # Commit the deletion to the SQLite database and reload the refreshed data
        self.model.submitAll()
        self.model.select()


    def clearContacts(self):
        """Remove all contacts in the database."""
        # Switch temporarily to OnManualSubmit so all row deletions batch into one transaction
        # PyQt6 requires the full EditStrategy enum path
        self.model.setEditStrategy(
            QSqlTableModel.EditStrategy.OnManualSubmit
        )

        # Remove every row starting from index 0 up to the current row count
        self.model.removeRows(0, self.model.rowCount())

        # Commit all pending deletions to SqLite at once
        self.model.submitAll()

        # Restore OnFieldChange edit strategy for live inline cell editing
        self.model.setEditStrategy(
            QSqlTableModel.EditStrategy.OnFieldChange
        )

        # Reload the empty table state into the model
        self.model.select()

        
