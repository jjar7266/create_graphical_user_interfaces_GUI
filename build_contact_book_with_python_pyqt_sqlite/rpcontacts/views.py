# -----------------------------------------------------------------------------
# File: rpcontacts/views.py
# Project: Build a Contact Book With Python, PyQt, and SQLite
# Author: Jose "Joe" Ruiz
# Tutorial Credit: Leodanis Pozo Ramos (Real Python)
# Date: December 22, 2026
# -----------------------------------------------------------------------------

"""This module provides views to manage the contacts table."""

# Import Qt namespace for scoped enums (updated from PyQt5 in the tutorial)
from PyQt6.QtCore import Qt

# Import core GUI classes from PyQt6 (updated from PyQt5 in the tutorial)
from PyQt6.QtWidgets import (
    QAbstractItemView, # Base class providing selection behavior enums for item views
    QDialog,           # Base class for pop-up dialog windows
    QDialogButtonBox,  # Container for standard dialog buttons (OK, Cancel, etc.)
    QFormLayout,       # Two-column layout pairing labels with input fields
    QHBoxLayout,       # Arrange child widgets horizontally from left to right
    QLineEdit,         # Single-line text input widget
    QMainWindow,       # Provides the main application window frame (menus, status bar, central widget)
    QMessageBox,       # Pop-up modal message/warning dialog
    QPushButton,       # Standard clickable command button widget
    QTableView,        # Model-based table widget used to display database records
    QVBoxLayout,       # Arranges child widgets vertically from top to bottom
    QWidget,           # Base class for all UI objects; used here as the central container
)

# Import the ContactsModel wrapper to connect SQLite data to the table view
from .model import ContactsModel


class Window(QMainWindow):
    """ Main Window."""

    def __init__(self, parent=None):
        """Initializer."""
        # Call the QMainWindow parent constructor to initialize the window properly
        super().__init__(parent)

        # Set the text displayed in the window's top title bar
        self.setWindowTitle("RP Contacts")

        # Set the initial window dimensions to 550 pixels wide by 250 pixels tall
        self.resize(550, 250)

        # Create a plain QWidget to act as the main container inside QMainWindow
        # Note: QmainWindow requires a central widget to hold layouts and child widgets
        # Named central_widget (snake case) to avoid shadowing QMainWindow.centralWidget()
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        # Create a horizontal box layout and attach it to the central widget
        self.main_layout = QHBoxLayout()
        self.central_widget.setLayout(self.main_layout)

        # Instantiate the contacts data model and build the main window GUI
        self.contactsModel = ContactsModel()
        self.setupUI()

    def setupUI(self):
        """Setup the main window's GUI."""
        # Create the table view widget and bind it to the QSqlTabelModel instance
        self.table = QTableView()
        self.table.setModel(self.contactsModel.model)

        # Configure the table so clicking any cell selects the entire row
        # PyQt6 requires the full selectionBehavior enum path
        self.table.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        # Automatically adjust column widths to fit their content
        self.table.resizeColumnsToContents()

        # Create the three action buttons and connect Add... to openAddDialog()
        self.addButton = QPushButton("Add...")
        self.addButton.clicked.connect(self.openAddDialog)
        self.deleteButton = QPushButton("Delete")
        self.deleteButton.clicked.connect(self.deleteContact)
        self.clearAllButton = QPushButton("Clear All")
        self.clearAllButton.clicked.connect(self.clearContacts)

        # Create a vertical layout to stack the buttons on the right side
        layout = QVBoxLayout()
        layout.addWidget(self.addButton)
        layout.addWidget(self.deleteButton)
        layout.addStretch()  # Push the clear All button down to the bottom of the column
        layout.addWidget(self.clearAllButton)

        # Add the contacts table on the left and the vertical button column on the right
        self.main_layout.addWidget(self.table)
        self.main_layout.addLayout(layout)


    def openAddDialog(self):
        """Open the Add Contact dialog."""
        # Instantiate the modal Add Contact dialog with Window as its parent
        dialog = AddDialog(self)

        # Execute the dialog modally and check if the user clicked Ok (Accepted)
        # PyQt6 requires the full QDialog.DialogCode enum path
        if dialog.exec() == QDialog.DialogCode.Accepted:
            self.contactsModel.addContact(dialog.data)
            self.table.resizeColumnsToContents()


    def deleteContact(self):
        """Delete the selected contact from the database."""
        # Get the 0-based index of the currently selected row in the table view
        row = self.table.currentIndex().row()

        # Exit early if no row is selected (or the table is empty, where row() returns -1)
        if row < 0:
            return

        # Display a modal warning dialog asking the user to confirm single-row deletion
        # PyQt6 requires the full QMessageBox.StandardButton enum path
        messageBox = QMessageBox.warning(
            self,
            "Warning!",
            "Do you want to remove the selected contact?",
            QMessageBox.StandardButton.Ok | QMessageBox.StandardButton.Cancel,
        )

        # Remove the selected contact row only if the user confirmed with Ok
        if messageBox == QMessageBox.StandardButton.Ok:
            self.contactsModel.deleteContact(row)


    def clearContacts(self):
        """Remove all contacts from the database."""
        # Display a modal warning dialog asking the user to confirm wiping all contacts
        # PyQt6 requires the full QMessageBox.StandardButton enum path
        messageBox = QMessageBox.warning(
            self,
            "Warning!",
            "Do you want to remove all your contacts?",
            QMessageBox.StandardButton.Ok | QMessageBox.StandardButton.Cancel,
        )

        # Wipe all contacts from the database only if the user confirmed with Ok
        if messageBox == QMessageBox.StandardButton.Ok:
            self.contactsModel.clearContacts()


class AddDialog(QDialog):
    """Add Contact dialog."""

    def __init__(self, parent=None):
        """Initializer."""
        # Initialize the QDialog parent with an optional parent window
        super().__init__(parent=parent)

        # Set the dialog window title
        self.setWindowTitle("Add Contact")

        # Create a vertical layout for the dialog
        # Named dialog_layout to avoid shadowing QDialog.layout()
        self.dialog_layout = QVBoxLayout()
        self.setLayout(self.dialog_layout)

        # Store validated contact data as a list once submitted (None if canceled/invalid)
        self.data = None

        # Build the dialog's form fields and OK/Cancel buttons
        self.setupUI()

    def setupUI(self):
        """Setup the Add Contact dialog's GUI."""
        # Create single-line text inputs for Name, Job, and Email
        self.nameField = QLineEdit()
        self.nameField.setObjectName("Name")
        self.jobField = QLineEdit()
        self.jobField.setObjectName("Job")
        self.emailField = QLineEdit()
        self.emailField.setObjectName("Email")

        # Arrange the input fields in a two-column form layout
        layout = QFormLayout()
        layout.addRow("Name:", self.nameField)
        layout.addRow("Job:", self.jobField)
        layout.addRow("Email:", self.emailField)
        self.dialog_layout.addLayout(layout)

        # Create standard horizontal OK and Cancel buttons and wire their signals
        # PyQt6 requires full orientation and StandardButton enum paths
        self.buttonsBox = QDialogButtonBox(self)
        self.buttonsBox.setOrientation(Qt.Orientation.Horizontal)
        self.buttonsBox.setStandardButtons(
            QDialogButtonBox.StandardButton.Ok
            | QDialogButtonBox.StandardButton.Cancel
        )
        self.buttonsBox.accepted.connect(self.accept)
        self.buttonsBox.rejected.connect(self.reject)
        self.dialog_layout.addWidget(self.buttonsBox)


    def accept(self):
        """Accept the data provided through the dialog."""
        # Initialize an empty list to collect each validated field's text
        self.data = []

        # Validate that every input field contains non-empty text
        for field in (self.nameField, self.jobField, self.emailField):
            if not field.text():
                QMessageBox.critical(
                    self,
                    "Error!",
                    f"You must provide a contact's {field.objectName()}",
                )
                self.data = None  # Reset .data so partial input is never stored
                return

            self.data.append(field.text())

        # Call QDialog.accept() to close the dialog and return QDialog.DialogCode.Accepted
        super().accept()
