# =============================================================
# https://realpython.com
# Course: Creating PyQt Layouts for GUI Applications
# Instructor: Christian Koch (Feb 2021)
# Coded by: Jose "Joe" Ruiz (12/2026)
# horizontal_layout_app.py
# =============================================================
# Creating a Horizontal Layout

# Import modules
import sys

from PyQt6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QPushButton,
    QWidget,
)


class Window(QWidget):
    """
    Main window demonstrating horizontal widget arrangement with QHBoxLayout.
    """

    def __init__(self):
        """
        Initialize the window and arrange buttons horizontally with stretch factors
        """
        super().__init__()
        self.setWindowTitle("QHBoxLayout Example")

        # Create a QHBoxLayout instance to arrange widgets from left to right
        layout = QHBoxLayout()

        # Add buttons with stretch factors (0 = minimum width, 1 and 2 = proportional extra space)
        layout.addWidget(QPushButton("Left-Most"), 0)
        layout.addWidget(QPushButton("Center"), 1)
        layout.addWidget(QPushButton("Right-Most"), 2)

        # Apply the horizontal layout to the parent QWidget window
        self.setLayout(layout)


if __name__ == "__main__":

    # Create the QApplication instance
    app = QApplication(sys.argv)

    # Instantiate and display the main application window
    window = Window()
    window.show()

    # Start the Qt event loop and cleanly exit Python when the window closes
    sys.exit(app.exec())
