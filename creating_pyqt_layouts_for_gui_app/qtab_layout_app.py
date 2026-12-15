# =============================================================
# https://realpython.com
# Course: Creating PyQt Layouts for GUI Applications
# Instructor: Christian Koch (Feb 2021)
# Coded by: Jose "Joe" Ruiz (12/2026)
# qtab_layout_app.py
# =============================================================
# Creating a Multiple Tab Layout

# Standard library imports
import sys

# Third-party PyQt6 imports
from PyQt6.QtWidgets import (
    QApplication,
    QCheckBox,
    QTabWidget,
    QVBoxLayout,
    QWidget,
)


class Window(QWidget):
    """
    Main window demonstrating a mulitpage tabbed interface with QTabWidget.
    """

    def __init__(self):
        """
        Initialize the window and populate a QTabWidget with General and Network tabs.
        """
        super().__init__()
        self.setWindowTitle("QTabWidget Example")
        self.resize(300, 110)

        # Create the top-level layout and assign it to the window
        layout = QVBoxLayout()
        self.setLayout(layout)

        # Create the QTabWidget container and register each tab page with a title
        tabs = QTabWidget()
        tabs.addTab(self.generalTabUI(), "General")
        tabs.addTab(self.networkTabUI(), "Network")

        # Add the tabbed widget to the main layout
        layout.addWidget(tabs)

    def generalTabUI(self):
        """
        Create and return the General setting tab page.
        """
        generalTab = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QCheckBox("General Option 1"))
        layout.addWidget(QCheckBox("General Option 2"))
        generalTab.setLayout(layout)
        return generalTab

    def networkTabUI(self):
        """
        Create and return the Network settings tab page.
        """
        networkTab = QWidget()
        layout = QVBoxLayout()
        layout.addWidget(QCheckBox("Network Option 1"))
        layout.addWidget(QCheckBox("Network Option 2"))
        networkTab.setLayout(layout)
        return networkTab


# Main entry point
if __name__ == "__main__":

    # Create the QApplication instance
    app = QApplication(sys.argv)

    # Instantiate and display the main application window
    window = Window()
    window.show()

    # Start the Qt event loop and cleanly exit Python when the window closes
    sys.exit(app.exec())

