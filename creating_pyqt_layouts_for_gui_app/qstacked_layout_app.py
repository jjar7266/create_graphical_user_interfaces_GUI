# =============================================================
# https://realpython.com
# Course: Creating PyQt Layouts for GUI Applications
# Instructor: Christian Koch (Feb 2021)
# Coded by: Jose "Joe" Ruiz (12/2026)
# qstacked_layout_app.py
# =============================================================
# QStackedLayout Example

# Standard library imports
import sys

# Third-party PyQt6 imports
from PyQt6.QtWidgets import (
    QApplication,
    QComboBox,
    QFormLayout,
    QLineEdit,
    QStackedLayout,
    QVBoxLayout,
    QWidget,
)


class Window(QWidget):
    """
    Main window demonstrating multipage switching with QStackedLayout.
    """

    def __init__(self):
        """
        Initialize the window, page selector combo box, and stacked form pages.
        """
        super().__init__()
        self.setWindowTitle("QStackedLayout Example")
        self.resize(310, 150)

        # Create the top-level vertical layout and assign it to the window
        layout = QVBoxLayout()

        # Create a QComboBox dropdown to switch between stacked pages
        self.pageCombo = QComboBox()
        self.pageCombo.addItems(["Page 1", "Page 2"])
        self.pageCombo.activated.connect(self.switchPage)

        # Create the QStackedLayout container (displays one child widget at a time)
        self.stackedLayout = QStackedLayout()

        # Build Page 1 (personal info form) and add it to the stack at index 0
        self.page1 = QWidget(self)
        self.page1Layout = QFormLayout()
        self.page1Layout.addRow("Name: ", QLineEdit())
        self.page1Layout.addRow("Address: ", QLineEdit())
        self.page1.setLayout(self.page1Layout)
        self.stackedLayout.addWidget(self.page1)

        # Build Page 2 (work info form) and add it to the stack at index 1
        self.page2 = QWidget(self)
        self.page2Layout = QFormLayout()
        self.page2Layout.addRow("Job: ", QLineEdit())
        self.page2Layout.addRow("Department: ", QLineEdit())
        self.page2.setLayout(self.page2Layout)
        self.stackedLayout.addWidget(self.page2)

        # Add the page selector and stacked layout to the top-level layout
        layout.addWidget(self.pageCombo)
        layout.addLayout(self.stackedLayout)

        # Apply the completed layout to the window last so size hints compute once
        self.setLayout(layout)

    def switchPage(self):
        """
        Switch the visible QStackedLayout page to match the selected combo box index.
        """
        self.stackedLayout.setCurrentIndex(
            self.pageCombo.currentIndex()
        )


# Main entry point
if __name__ == "__main__":

    # Create the QApplication instance
    app = QApplication(sys.argv)

    # Instantiate and display the main application window
    window = Window()
    window.show()

    # Start the Qt event loop and cleanly exit Python when the window closes
    sys.exit(app.exec())


