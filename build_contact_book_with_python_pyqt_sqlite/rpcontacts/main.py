# -----------------------------------------------------------------------------
# File: rpcontacts/main.py
# Project: Build a Contact Book With Python, PyQt, and SQLite
# Author: Jose "Joe" Ruiz
# Tutorial Credit: Leodanis Pozo Ramos (Real Python)
# Date: December 22, 2026
# -----------------------------------------------------------------------------

"""This module provides RP contacts application."""

# Standard library import used for command-line arguments and clean app exit
import sys

# Import QApplication to manage the GUI application's control flow and main settings
from PyQt6.QtWidgets import QApplication

# Import the database connection helper and the custom main window class
from .database import createConnection
from .views import Window


def main():
    """RP contacts main function."""
    # Create the QApplication instance (required before creating any GUI widgets.)
    # sys.argv passes any command-line arguments to the Qt application
    app = QApplication(sys.argv)

    # Attempt to connect to the SQLite database before creating any windows
    # If the connection fails, exit immediately with status code 1 (error)
    if not createConnection("contacts.sqlite"):
        sys.exit(1)

    # Instantiate and display the main application window
    win = Window()
    win.show()

    # Start the Qt event loop with app.exec() and pass its exit status to sys.exit()
    # This keeps the window responsive until the user closes it
    sys.exit(app.exec())
