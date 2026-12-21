"""Sample Editor application integrating Qt Designer UIs with PyQt6."""

from pathlib import Path
import sys

from PyQt6.QtWidgets import QApplication, QDialog, QMainWindow, QMessageBox
from PyQt6.uic.load_ui import loadUi

from main_window_ui import Ui_MainWindow

# Anchor UI paths to this script's directory so the app runs from any folder
ROOT_DIR = Path(__file__).resolve().parent
FIND_REPLACE_UI = ROOT_DIR / "ui" / "find_replace.ui"


class Window(QMainWindow, Ui_MainWindow):
    """Main application window combining QMainWindow with compiled Ui_MainWindow."""

    def __init__(self, parent=None):
        super().__init__(parent)
        # Build all menus, toolbars, central QTextEdit, and status bar from main_window_ui.py
        self.setupUi(self)
        self.setWindowTitle("Sample Editor")
        self.connectSignalsSlots()

    def connectSignalsSlots(self):
        """Wire menu and toolbar QAction triggers to their handler methods."""
        self.action_Exit.triggered.connect(self.close)
        self.actionFind_and_Replace.triggered.connect(self.findAndReplace)
        self.action_About.triggered.connect(self.about)

    def findAndReplace(self):
        """Launch the modal Find and Replace dialog loaded dynamically from .ui."""
        dialog = FindReplaceDialog(self)
        dialog.exec()

    def about(self):
        """Display an informational About dialog using built-in QMessageBox."""
        QMessageBox.about(
            self,
            "About Sample Editor",
            "<p>A sample text editor app built with:</p>"
            "<p>- PyQt6</p>"
            "<p>- Qt Designer</p>"
            "<p>- Python</p>",
        )


class FindReplaceDialog(QDialog):
    """Custom dialog whose layout and widgets are loaded dynamically at runtime."""

    def __init__(self, parent=None):
        super().__init__(parent)
        # Load the XML layout directly into this QDialog instance
        loadUi(str(FIND_REPLACE_UI), self)


def main():
    """Create the QApplication, display the main window, and start the event loop."""
    app = QApplication(sys.argv)
    win = Window()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
