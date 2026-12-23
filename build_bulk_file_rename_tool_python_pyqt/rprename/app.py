# -----------------------------------------------------------------------------
# File: rprename/app.py
# Project: Build a Bulk File Rename Tool With Python and PyQt
# Author: Jose "Joe" Ruiz
# Tutorial Credit: Leodanis Pozo Ramos (Real Python)
# Date: December 22, 2026
# -----------------------------------------------------------------------------

"""This module provides the RP Renamer application entry function."""

# Import sys to pass command-line arguments to QApplication and exit cleanly
import sys

# Import QApplication to manage the GUI event loop
from PyQt6.QtWidgets import QApplication

# Import the main window class
from .views import Window


def main():
    """Create and run the RP Renamer application."""
    # Instantiate the PyQt6 application object
    app = QApplication(sys.argv)

    # Create and display the main RP Renamer window
    win = Window()
    win.show()

    # Start the event loop and exit with its return status code
    sys.exit(app.exec())

    
