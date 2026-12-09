# =============================================================
# https://realpython.com
# Course: Python and PyQt: Creating Menus, Toolbars, and Status Bars
# Instructor: Leodanis Pozo Ramos (Nov 16, 2020)
# Coded by: Jose "Joe" Ruiz (12/2026)
# sample_app.py
# =============================================================

# Import modules
import sys

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QLabel, QMainWindow


class Window(QMainWindow):
    """
    Main application window providing a frame for menus, toolbars,
    and a status bar.
    """

    def __init__(self, parent=None):
        """
        Initialize the main window and set up its central widget.
        """
        super().__init__(parent)

        # Configure the window title bar and initial dimensions (width, height)
        self.setWindowTitle("Python Menus & Toolbars")
        self.resize(400, 200)

        # Create a QLabel to serve as the central placeholder widget
        # Named 'central_widget' (snake_case) to avoid shadowing QMainWindow.centralWidget()
        self.central_widget = QLabel("Hello, World")

        # Center the label text both horizontally and vertically using PyQt6 scoped enums
        self.central_widget.setAlignment(
            Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter
        )

        # Attach the widget to the center area of the QMainWindow layout
        self.setCentralWidget(self.central_widget)


if __name__ == "__main__":
    # Create the QApplication instance (required once per PyQt GUI application)
    app = QApplication(sys.argv)

    # Instantiate and display the main application window
    win = Window()
    win.show()

    # Start the Qt event loop and cleanly exit Python when the window closes
    sys.exit(app.exec())


