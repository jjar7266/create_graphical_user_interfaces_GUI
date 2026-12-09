# =============================================================
# https://realpython.com
# Course: Python and PyQt: Creating Menus, Toolbars, and Status Bars
# Instructor: Leodanis Pozo Ramos (Nov 16, 2020)
# Coded by: Jose "Joe" Ruiz (12/2026)
# toolbars_app.py
# =============================================================

# Import modules
import sys

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QApplication, QLabel, QMainWindow, QMenu, QToolBar


class Window(QMainWindow):
    """
    Main application window demonstrating menu bars and toolbars.
    """

    def __init__(self, parent=None):
        """
        Initialize the main window, central widget, menu bar, and toolbars.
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

        # Build and attach the top menu bar and toolbars
        self._createMenuBar()
        self._createToolBars()

    def _createMenuBar(self):
        """
        Create the main menu bar and populate it with File, Edit, and Help menus.
        """
        menuBar = self.menuBar()
        assert menuBar is not None

        # Approach 1: Instantiate a QMenu object explicitly, then add it to the menu bar
        fileMenu = QMenu("&File", self)
        menuBar.addMenu(fileMenu)

        # Approach 2: Create and add menus directly using string titles
        editMenu = menuBar.addMenu("&Edit")
        helpMenu = menuBar.addMenu("&Help")

    def _createToolBars(self):
        """
        Create File, Edit, and Help toolbars using all three addToolBar() overloads.
        """
        # Approach 1: Create and insert a toolbar into the top area using a title string
        fileToolBar = self.addToolBar("File")

        # Approach 2: Instantiate a QToolBar object explicitly, then add it to the top area
        editToolBar = QToolBar("Edit", self)
        self.addToolBar(editToolBar)

        # Approach 3: Instantiate a QToolBar object and dock it in a specific toolbar area
        # PyQt6 requires scoped Qt.ToolBarArea.LeftToolBarArea instead of Qt.LeftToolBarArea
        helpToolBar = QToolBar("Help", self)
        self.addToolBar(Qt.ToolBarArea.LeftToolBarArea, helpToolBar)


if __name__ == "__main__":
    # Create the QApplication instance
    app = QApplication(sys.argv)

    # Instantiate and display the main application window
    win = Window()
    win.show()

    # Start the Qt event loop and cleanly exit Python when the window closes
    sys.exit(app.exec())
    

