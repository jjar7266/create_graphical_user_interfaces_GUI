# =============================================================
# https://realpython.com
# Course: Python and PyQt: Creating Menus, Toolbars, and Status Bars
# Instructor: Leodanis Pozo Ramos (Nov 16, 2020)
# Coded by: Jose "Joe" Ruiz (12/2026)
# status_bar_app.py
# =============================================================

# Import modules
from functools import partial
from pathlib import Path
import sys

# Third-party PyQt6 imports
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction, QIcon, QKeySequence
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
    Main application window demonstrating status bars and temporary messages.
    """

    def __init__(self, parent=None):
        """
        Initialize the main window, widgets, actions, menus,
        toolbars, and status bar.
        """
        super().__init__(parent)

        # Configure the window title bar and initial dimensions (width, height)
        self.setWindowTitle("Python Menus & Toolbars")
        self.resize(400, 200)

        # Create a QLabel to serve as the central placeholder widget
        self.central_widget = QLabel("Hello, World!")
        self.central_widget.setAlignment(
            Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter
        )
        self.setCentralWidget(self.central_widget)

        # Build actions, menus, toolbars, status bar, and wire signals to slots
        self._createActions()
        self._createMenuBar()
        self._createToolBars()
        self._createStatusBar()
        self._connectActions()


    def _createActions(self):
        """
        Create reusable QAction objects and assign string and StandardKey shortcuts.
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

        # Assign string-based keyboard shortcuts to File actions
        self.newAction.setShortcut("Ctrl+N")
        self.openAction.setShortcut("Ctrl+O")
        self.saveAction.setShortcut("Ctrl+S")

        # Edit actions
        self.copyAction = QAction(
            QIcon(str(RESOURCES_DIR / "edit-copy.svg")), "&Copy", self
        )

        self.pasteAction = QAction(
            QIcon(str(RESOURCES_DIR / "edit-paste.svg")), "&Paste", self
        )

        self.cutAction = QAction(
            QIcon(str(RESOURCES_DIR / "edit-cut.svg")), "C&ut", self
        )

        # Assign platform-standard keyboard shortcuts using PyQt6 QKeySequence.StandardKey
        self.copyAction.setShortcut(QKeySequence.StandardKey.Copy)
        self.pasteAction.setShortcut(QKeySequence.StandardKey.Paste)
        self.cutAction.setShortcut(QKeySequence.StandardKey.Cut)

        # Submenu actions
        self.findAction = QAction("Find...", self)
        self.replaceAction = QAction("Replace...", self)

        # Help actions
        self.helpContentAction = QAction(
            QIcon(str(RESOURCES_DIR / "help-content.svg")), "&Help Content", self
        )
        self.aboutAction = QAction("&About", self)


    def _createMenuBar(self):
        """
        Create the main menu bar and add the dynamic Open Recent submenu.
        """
        menuBar = self.menuBar()
        assert menuBar is not None

        # File menu
        fileMenu = QMenu("&File", self)
        menuBar.addMenu(fileMenu)
        fileMenu.addAction(self.newAction)
        fileMenu.addAction(self.openAction)

        # Add an initially empty Open Recent submenu to populate dynamically
        self.openRecentMenu = fileMenu.addMenu("Open Recent")
        assert self.openRecentMenu is not None

        fileMenu.addAction(self.saveAction)
        fileMenu.addSeparator()
        fileMenu.addAction(self.exitAction)

        # Edit menu
        editMenu = menuBar.addMenu("&Edit")
        assert editMenu is not None
        editMenu.addAction(self.copyAction)
        editMenu.addAction(self.pasteAction)
        editMenu.addAction(self.cutAction)
        editMenu.addSeparator()

        # Find and Replace submenu inside the Edit menu
        findMenu = editMenu.addMenu("Find and Replace")
        assert findMenu is not None
        findMenu.addAction(self.findAction)
        findMenu.addAction(self.replaceAction)

        # Help menu
        helpMenu = menuBar.addMenu(
            QIcon(str(RESOURCES_DIR / "help-content.svg")), "&Help"
        )
        assert helpMenu is not None
        helpMenu.addAction(self.helpContentAction)
        helpMenu.addAction(self.aboutAction)


    def _createToolBars(self):
        """
        Create File, Edit, and Help toolbars and separate the QSpinBox widget.
        """
        # File toolbar (locked in the top area)
        fileToolBar = self.addToolBar("File")
        assert fileToolBar is not None
        fileToolBar.setMovable(False)
        fileToolBar.addAction(self.newAction)
        fileToolBar.addAction(self.openAction)
        fileToolBar.addAction(self.saveAction)

        # Edit toolbar (movable in the top area)
        editToolBar = QToolBar("Edit", self)
        self.addToolBar(editToolBar)
        editToolBar.addAction(self.copyAction)
        editToolBar.addAction(self.pasteAction)
        editToolBar.addAction(self.cutAction)
        editToolBar.addSeparator()

        # Embed a QSpinBox widget on the Edit toolbar
        self.fontSizeSpinBox = QSpinBox()
        self.fontSizeSpinBox.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        editToolBar.addWidget(self.fontSizeSpinBox)

        # Help toolbar (docked on the left area)
        helpToolBar = QToolBar("Help", self)
        self.addToolBar(Qt.ToolBarArea.LeftToolBarArea, helpToolBar)


    def _createStatusBar(self):
        """
        Create the main window status bar and show a temporary Ready message.
        """
        # Retrieve the default QStatusBar provided by QMainWindow
        self.statusbar = self.statusBar()
        assert self.statusbar is not None

        # Display a temporary message for 3000 milliseconds (3 seconds)
        self.statusbar.showMessage("Ready", 3000)


    def contextMenuEvent(self, event):
        """
        Build and display a context menu with a separator on right-click.
        """
        assert event is not None
        menu = QMenu(self)

        # Add File actions
        menu.addAction(self.newAction)
        menu.addAction(self.openAction)
        menu.addAction(self.saveAction)

        # Create and insert a separator action between File and Edit options
        separator = QAction(self)
        separator.setSeparator(True)
        menu.addAction(separator)

        # Add Edit actions
        menu.addAction(self.copyAction)
        menu.addAction(self.pasteAction)
        menu.addAction(self.cutAction)

        # Launch the context menu at the cursor's global screen position (PyQt6: exec)
        menu.exec(event.globalPos())


    def _connectActions(self):
        """
        Connect each QAction's triggered signal and menu
        aboutToShow signal to slots.
        """
        # Connect File actions
        self.newAction.triggered.connect(self.newFile)
        self.openAction.triggered.connect(self.openFile)
        self.saveAction.triggered.connect(self.saveFile)
        self.exitAction.triggered.connect(self.close)

        # Connect Edit actions
        self.copyAction.triggered.connect(self.copyContent)
        self.pasteAction.triggered.connect(self.pasteContent)
        self.cutAction.triggered.connect(self.cutContent)

        # Connect Find and Replace submenu actions
        self.findAction.triggered.connect(self.findText)
        self.replaceAction.triggered.connect(self.replaceText)

        # Connect Help actions
        self.helpContentAction.triggered.connect(self.helpContent)
        self.aboutAction.triggered.connect(self.about)

        # Connect Open Recent menu's aboutToShow signal to populate entries dynamically
        assert self.openRecentMenu is not None
        self.openRecentMenu.aboutToShow.connect(self.populateOpenRecent)


    # ===== SLOTS =====
    def newFile(self):
        """
        Slot for creating a new file.
        """
        self.central_widget.setText("<b>File > New</b> clicked")

    def openFile(self):
        """
        Slot for opening an existing file.
        """
        self.central_widget.setText("<b>File > Open...</b> clicked")

    def saveFile(self):
        """
        Slot for saving the current file.
        """
        self.central_widget.setText("<b>File > Save</b> clicked")

    def copyContent(self):
        """
        Slot for copying selected content.
        """
        self.central_widget.setText("<b>Edit > Copy</b> clicked")

    def pasteContent(self):
        """
        Slot for pasting content.
        """
        self.central_widget.setText("<b>Edit > Paste</b> clicked")

    def cutContent(self):
        """
        Slot for cutting selected content.
        """
        self.central_widget.setText("<b>Edit > Cut</b> clicked")

    def findText(self):
        """
        Slot for opening the Find dialog.
        """
        self.central_widget.setText("<b>Edit > Find and Replace > Find...</b> clicked")

    def replaceText(self):
        """
        Slot for opening the Replace dialog.
        """
        self.central_widget.setText(
            "<b>Edit > Find and Replace > Replace...</b> clicked"
        )

    def helpContent(self):
        """
        Slot for launching help documentation.
        """
        self.central_widget.setText("<b>Help > Help Content...</b> clicked")

    def about(self):
        """
        Slot for displaying the About dialog.
        """
        self.central_widget.setText("<b>Help > About...</b> clicked")

    def populateOpenRecent(self):
        """
        Dynamically clear and rebuild the Open Recent submenu before is appears.
        """
        assert self.openRecentMenu is not None
        # Step 1: Remove old options from the menu so duplicates don't pile up
        self.openRecentMenu.clear()

        # Step 2: Dynamically create QAction objects bound via functools.partial
        actions = []
        filenames = [f"File-{n}" for n in range(5)]
        for filename in filenames:
            action = QAction(filename, self)
            action.triggered.connect(partial(self.openRecentFile, filename))
            actions.append(action)

        # Step 3: Batch-add the newly created actions to the submenu
        self.openRecentMenu.addActions(actions)

    def openRecentFile(self, filename):
        """
        Slot called when a dynamically generated recent-file action is clicked.
        """
        self.central_widget.setText(f"<b>{filename}</b> opened")


if __name__ == "__main__":

    # Create the QApplication instance
    app = QApplication(sys.argv)

    # Instantiate and display the main applicaton window
    win = Window()
    win.show()

    # Start the Qt event loop and cleanly exit Python when the window closes
    sys.exit(app.exec())
