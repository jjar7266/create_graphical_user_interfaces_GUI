# =============================================================
# https://realpython.com
# Course: Python and PyQt: Creating Menus, Toolbars, and Status Bars
# Instructor: Leodanis Pozo Ramos (Nov 16, 2020)
# Coded by: Jose "Joe" Ruiz (12/2026)
# custom_toolbar_app.py
# =============================================================

# Import modules
from pathlib import Path
import sys

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction, QIcon
from PyQt6.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QMenu,
    QSpinBox,
    QToolBar,
)

# Resolve the resources directory relative to this script
RESOURCES_DIR = Path(__file__).resolve().parent / "resources"


class Window(QMainWindow):
    """
    Main application window demonstrating adding widgets to a QToolBar.
    """

    def __init__(self, parent=None):
        """
        Initialize the main window, central widget, actions,
        menu bar, and toolbars.
        """
        super().__init__(parent)

        # Configure the window title bar and initial dimensions (width, height)
        self.setWindowTitle("Python Menus & Toolbars")
        self.resize(400, 200)

        # Create a QLabel to serve as the central placeholder widget
        self.central_widget = QLabel("Hello, World")
        self.central_widget.setAlignment(
            Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter
        )
        self.setCentralWidget(self.central_widget)

        # Create QAction instances BEFORE building menus and toolbars that reference them
        self._createActions()
        self._createMenuBar()
        self._createToolBars()

    def _createActions(self):
        """
        Create reusable QAction objects for File, Edit, and Help commands.
        """
        # File actions
        self.newAction = QAction(self)
        self.newAction.setText("&New")
        self.newAction.setIcon(QIcon(str(RESOURCES_DIR / "file-new.svg")))

        self.openAction = QAction(
            QIcon(str(RESOURCES_DIR / "file-open.svg")), "&Open...", self
        )

        self.saveAction = QAction(
            QIcon(str(RESOURCES_DIR / "file-save.svg")), "&Save", self
        )

        self.exitAction = QAction(
            QIcon(str(RESOURCES_DIR / "file-exit.svg")), "&Exit", self
        )

        # Edit actions
        self.copyAction = QAction(
            QIcon(str(RESOURCES_DIR / "edit-copy.svg")), "&Copy", self
        )

        self.pasteAction = QAction(
            QIcon(str(RESOURCES_DIR / "edit-paste.svg")), "&Paste", self
        )

        self.cutAction = QAction(
            QIcon(str(RESOURCES_DIR / "edit-cut.svg")), "c&ut", self
        )

        # Help actions
        self.helpContentAction = QAction(
            QIcon(str(RESOURCES_DIR / "help-content.svg")), "&Help Content", self
        )

        self.aboutAction = QAction("&About", self)

    def _createMenuBar(self):
        """
        Create the main menu bar with File, Edit (including submenu),
        and Help menus.
        """
        menuBar = self.menuBar()
        assert menuBar is not None

        # File menu
        fileMenu = QMenu("&File", self)
        menuBar.addMenu(fileMenu)
        fileMenu.addAction(self.newAction)
        fileMenu.addAction(self.openAction)
        fileMenu.addAction(self.saveAction)
        fileMenu.addAction(self.exitAction)

        # Edit menu
        editMenu = menuBar.addMenu("&Edit")
        assert editMenu is not None
        editMenu.addAction(self.copyAction)
        editMenu.addAction(self.pasteAction)
        editMenu.addAction(self.cutAction)

        # Find and Replace submenu inside the Edit menu
        findMenu = editMenu.addMenu("Find and Replace")
        assert findMenu is not None
        findMenu.addAction("Find...")
        findMenu.addAction("Replace...")

        # Help menu
        helpMenu = menuBar.addMenu(
            QIcon(str(RESOURCES_DIR / "help-content.svg")), "&Help"
        )
        assert helpMenu is not None
        helpMenu.addAction(self.helpContentAction)
        helpMenu.addAction(self.aboutAction)

    def _createToolBars(self):
        """
        Create File, Edit, and Help toolbars and lock the File toolbar in place.
        """
        # File toolbar (locked in the top area so users cannot drag or float it)
        fileToolBar = self.addToolBar("File")
        assert fileToolBar is not None
        fileToolBar.setMovable(False)
        fileToolBar.addAction(self.newAction)
        fileToolBar.addAction(self.openAction)
        fileToolBar.addAction(self.saveAction)

        # Edit toolbar (remains movable and floatable in the top area)
        editToolBar = QToolBar("Edit", self)
        self.addToolBar(editToolBar)
        editToolBar.addAction(self.copyAction)
        editToolBar.addAction(self.pasteAction)
        editToolBar.addAction(self.cutAction)

        # Embed a QSpinBox widget on the Edit toolbar for numeric
        # selection (e.g., font size).
        # PyQt6 requires scoped Qt.FocusPolicy.NOFOCUS instead of Qt.NoFocus
        self.fontSizeSpinBox = QSpinBox()
        self.fontSizeSpinBox.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        editToolBar.addWidget(self.fontSizeSpinBox)

        # Help toolbar (docked on the left area)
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


