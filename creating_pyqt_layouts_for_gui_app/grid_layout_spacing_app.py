# =============================================================
# https://realpython.com
# Course: Creating PyQt Layouts for GUI Applications
# Instructor: Christian Koch (Feb 2021)
# Coded by: Jose "Joe" Ruiz (12/2026)
# grid_layout_spacing_app.py
# =============================================================
# Controlling Space in Grids and Forms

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
    Main window demonstrating spacing controls inside a QGridLayout
    """

    def __init__(self):
        """
        Initialize the window and configure horizontal/vertical grid spacing.
        """
        super().__init__()
        self.setWindowTitle("QGridlayout Spacing Example")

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

        # Control spacing (in pixels) between cells in grids and forms:
        
        # layout.setSpacing(150)            # Sets both horizontal and vertical spacing equally
        # layout.setVerticalSpacing(150)    # Sets spacing only between rows
        layout.setHorizontalSpacing(150)    # Sets spacing only between columns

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
