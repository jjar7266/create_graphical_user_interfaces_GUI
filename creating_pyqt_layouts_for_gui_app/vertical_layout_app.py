# =============================================================
# https://realpython.com
# Course: Creating PyQt Layouts for GUI Applications
# Instructor: Christian Koch (Feb 2021)
# Coded by: Jose "Joe" Ruiz (12/2026)
# vertical_layout_app.py
# =============================================================
# Creating a Vertical Layout

# Import modules
import sys

from PyQt6.QtWidgets import (
    QApplication,
    QVBoxLayout,
    QPushButton,
    QWidget,
)


class Window(QWidget):
    """
    Main window demonstrating vertical widget arrangement with QVBoxLayout.
    """

    def __init__(self):
        """
        Initialize the window, set dimensions, and stack buttons vertically.
        """
        super().__init__()
        self.setWindowTitle("QVBoxLayout Example")
        self.resize(310, 150)


        # Create a QVBoxLayout instance to stack widgets from top to bottom
        layout = QVBoxLayout()

        # Add push buttons sequentially to the vertical layout
        layout.addWidget(QPushButton("Top"))
        layout.addWidget(QPushButton("Center"))
        layout.addWidget(QPushButton("Bottom"))

        # Apply the vertical layout to the parent QWidget window
        self.setLayout(layout)


if __name__ == "__main__":

    # Create the QApplication instance
    app = QApplication(sys.argv)

    # Instantiate and display the main application window
    window = Window()
    window.show()

    # Start the Qt event loop and cleanly exit Python when the window closes
    sys.exit(app.exec())

    


