# =============================================================
# https://realpython.com
# Course: Creating PyQt Layouts for GUI Applications
# Instructor: Christian Koch (Feb 2021)
# Coded by: Jose "Joe" Ruiz (12/2026)
# nesting_layout_app.py
# =============================================================
# Nesting Layouts

# Standard library imports
import sys

# Third-party PyQt6 imports
from PyQt6.QtWidgets import (
    QApplication,
    QCheckBox,
    QFormLayout,
    QLineEdit,
    QVBoxLayout,
    QWidget,
)


class Window(QWidget):
    """
    Main window demonstrating nested QFormLayout and QVBoxLayout managers.
    """

    def __init__(self):
        """
        Initialize the window and nest form and checkbox layouts inside an outer layout.
        """
        super().__init__()
        self.setWindowTitle("Nested Layouts Example")
        self.resize(310, 150)

        # Create the top-level outer vertical layout
        outerLayout = QVBoxLayout()

        # Create an inner form layout for the label and line edit
        topLayout = QFormLayout()
        topLayout.addRow("Some text: ", QLineEdit())

        # Create a second inner vertical layout for the checkboxes
        optionsLayout = QVBoxLayout()
        optionsLayout.addWidget(QCheckBox("Option one"))
        optionsLayout.addWidget(QCheckBox("Option two"))
        optionsLayout.addWidget(QCheckBox("Option three"))

        # Nest the inner layout inside the outer layout using addLayout()
        outerLayout.addLayout(topLayout)
        outerLayout.addLayout(optionsLayout)

        # Set the window's main layout
        self.setLayout(outerLayout)


# Main entry point
if __name__ == "__main__":

    # Create the QApplication instance
    app = QApplication(sys.argv)

    # Instantiate and display the main application window
    window = Window()
    window.show()

    # Start the Qt event loop and cleanly exit Python when the window closes
    sys.exit(app.exec())


