# =============================================================
# https://realpython.com
# Course: Creating PyQt Layouts for GUI Applications
# Instructor: Christian Koch (Feb 2021)
# Coded by: Jose "Joe" Ruiz (12/2026)
# form_layout_app.py
# =============================================================
# Creating a Form Layout

# Standard library imports
import sys

# Third-party PyQt6 imports
from PyQt6.QtWidgets import (
    QApplication,
    QFormLayout,
    QLabel,
    QLineEdit,
    QWidget,
)


class Window(QWidget):
    """
    Main window demonstrating two-column input forms with QFormLayout.
    """

    def __init__(self):
        """
        Initialize the window and arrange label-field rows using QFormLayout.
        """
        super().__init__()
        self.setWindowTitle("QFormLayout Example")
        self.resize(310, 150)

        # Create a QFormLayout instance to pair descriptive labels with input fields
        layout = QFormLayout()

        # Approach 1: Pass a string label directly (PyQt creates the Qlabel automatically)
        layout.addRow("Name: ", QLineEdit())
        layout.addRow("Job: ", QLineEdit())

        # Approach 2: Instantiate a QLabel explicitly for custom styling or object access
        emailLabel = QLabel("Email: ")
        layout.addRow(emailLabel, QLineEdit())

        # Apply the form layout to the parent QWidget window
        self.setLayout(layout)


# Main entry point
if __name__ == "__main__":

    # Create the QApplication instance
    app = QApplication(sys.argv)

    # Instantiate and display the main application window
    window = Window()
    window.show()

    # Start the Qt event loop and cleanly exit Python when the window closes
    sys.exit(app.exec())

