# -----------------------------------------------------------------------------
# File: rpcontacts/views.py
# Project: Build a Contact Book With Python, PyQt, and SQLite
# Author: Jose "Joe" Ruiz
# Tutorial Credit: Leodanis Pozo Ramos (Real Python)
# Date: December 22, 2026
# -----------------------------------------------------------------------------

"""This module provides views to manage the contacts table."""

# Import core GUI classes from PyQt6 (updated from PyQt5 in the tutorial)
from PyQt6.QtWidgets import (
    QAbstractItemView, # Base class providing selection behavior enums for item views
    QHBoxLayout,       # Arrange child widgets horizontally from left to right
    QMainWindow,       # Provides the main application window frame (menus, status bar, central widget)
    QPushButton,       # Standard clickable command button widget
    QTableView,        # Model-based table widget used to display database records
    QVBoxLayout,       # Arranges child widgets vertically from top to bottom
    QWidget,           # Base class for all UI objects; used here as the central container
)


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

        # Build and arrange all child widgets inside the main window
        self.setupUI()

    def setupUI(self):
        """Setup the main window's GUI."""
        # Create the table view widget that will display the contacts list
        self.table = QTableView()

        # Configure the table so clicking any cell selects the entire row
        # PyQt6 requires the full selectionBehavior enum path
        self.table.setSelectionBehavior(
            QAbstractItemView.SelectionBehavior.SelectRows
        )

        # Automatically adjust column widths to fit their content
        self.table.resizeColumnsToContents()

        # Create the three action buttons for managing contacts
        self.addButton = QPushButton("Add...")
        self.deleteButton = QPushButton("Delete")
        self.clearAllButton = QPushButton("Clear All")

        # Create a vertical layout to stack the buttons on the right side
        layout = QVBoxLayout()
        layout.addWidget(self.addButton)
        layout.addWidget(self.deleteButton)
        layout.addStretch()  # Push the clear All button down to the bottom of the column
        layout.addWidget(self.clearAllButton)

        # Add the contacts table on the left and the vertical button column on the right
        self.main_layout.addWidget(self.table)
        self.main_layout.addLayout(layout)

