# =============================================================
# https://realpython.com
# Course: Creating PyQt Layouts for GUI Applications
# Instructor: Christian Koch (Feb 2021)
# Coded by: Jose "Joe" Ruiz (12/2026)
# advanced_grid_layout_app.py
# =============================================================
# More Advanced Grid Layouts

# Standard library imports
import sys

# Third-party PyQt6 imports
from PyQt6.QtWidgets import (
    QApplication,
    QGridLayout,
    QPushButton,
    QWidget,
)


class Window(QWidget):
    """
    Main window demonstrating row and column spanning with QGridLayout.
    """

    def __init__(self):
        """
        Initialize the window and span a button across two grid columns.
        """
        super().__init__()
        self.setWindowTitle("Advanced QGridLayout Example")

        # Create a QGridLayout instance
        layout = QGridLayout()

        # Row 0: Two single-cell buttons in columns 0 and 1
        layout.addWidget(QPushButton("Button at (0, 0)"), 0, 0)
        layout.addWidget(QPushButton("Button at (0, 1)"), 0, 1)

        # Row 1: Span 1 row tall and 2 columns wide starting at (1, 0)
        # Signature: addWidget(widget, row, column, rowSpan, columnSpan)
        layout.addWidget(QPushButton("Button Spans two Cols"), 1, 0, 1, 2)

        # Apply the grid layout to the parent QWidget window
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
    

