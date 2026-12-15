# =============================================================
# https://realpython.com
# Course: Creating PyQt Layouts for GUI Applications
# Instructor: Christian Koch (Feb 2021)
# Coded by: Jose "Joe" Ruiz (12/2026)
# grid_layout_app.py
# =============================================================
# Creating a Grid Layout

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
    Main window demonstrating two-dimensional grid arrangement with QGridLayout
    """

    def __init__(self):
        """
        Initialize the window and arrange buttons in a 3x3 row-column grid.
        """
        super().__init__()
        self.setWindowTitle("QGridlayout Example")

        # Create a QGridLayout instance to position widgets by (row, column) coordinates
        layout = QGridLayout()

        # Row 0 (top row, columns 0 to 2)
        layout.addWidget(QPushButton("Button at (0, 0)"), 0, 0)
        layout.addWidget(QPushButton("Button at (0, 1)"), 0, 1)
        layout.addWidget(QPushButton("Button at (0, 2)"), 0, 2)

        # Row 1 (middle row, columns 0 to 2)
        layout.addWidget(QPushButton("Button at (1, 0)"), 1, 0)
        layout.addWidget(QPushButton("Button at (1, 1)"), 1, 1)
        layout.addWidget(QPushButton("Button at (1, 2)"), 1, 2)

        # Row 2 (bottom row, columns 0 to 2)
        layout.addWidget(QPushButton("Button at (2, 0)"), 2, 0)
        layout.addWidget(QPushButton("Button at (2, 1)"), 2, 1)
        layout.addWidget(QPushButton("Button at (2, 2)"), 2, 2)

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
