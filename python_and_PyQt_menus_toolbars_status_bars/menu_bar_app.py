# =============================================================
# https://realpython.com
# Course: Python and PyQt: Creating Menus, Toolbars, and Status Bars
# Instructor: Leodanis Pozo Ramos (Nov 16, 2020)
# Coded by: Jose "Joe" Ruiz (12/2026)
# menu_bar_app.py
# =============================================================

# Import modules
import sys

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QLabel, QMainWindow, QMenu


class Window(QMainWindow):
    """
    Main application window demonstrating menu bar and menu creation.
    """

    def __init__(self, parent=None):
        """
        Initialize the main window, central widget, and menu bar.
        """
        super().__init__(parent)

        # Configure the window title bar and initial dimensions (width, height)
        self.setWindowTitle("Python Menus & Toolbars")
        self.resize(400, 200)

        # Create a QLabel to serve as the central placeholder widget
        # Named 'central_widget' (snake_case) to avoid shadowing QMainWindow.centralWidget()
        self.central_widget = QLabel("Hello, World")
        self.central_widget.setAlignment(
            Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter
        )
        self.setCentralWidget(self.central_widget)

        # Build and attach the top menu bar
        self._createMenuBar()

    def _createMenuBar(self):
        """
        Create the main menu bar and populate it with File, Edit and Help menus.
        """
        # Retrieve the default QMenuBar provided by QMainWindow
        menuBar = self.menuBar()
        assert menuBar is not None

        # Approach 1: Instantiate a QMenu object explicitly, then add it to the menu bar
        # The '&' prefix defines an accelerator key (Alt+F on Windows/Linux)
        fileMenu = QMenu("&File", self)
        menuBar.addMenu(fileMenu)

        # Approach 2: Create and add menus directly using string titles
        editMenu = menuBar.addMenu("&Edit")
        helpMenu = menuBar.addMenu("&Help")


if __name__ == "__main__":
    # Create the QApplication instance
    app = QApplication(sys.argv)

    # Instantiate and display the main application window
    win = Window()
    win.show()

    # Start the Qt event loop and cleanly exit Python when the window closes
    sys.exit(app.exec())

