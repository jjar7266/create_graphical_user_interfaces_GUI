# ======================================================
# https://realpython.com/
# COURSE: Use PyQt's QThread to Prevent Freezing GUIs
# Instructor: Leodanis Pozo Ramos (Dec 09, 2026)
# Student: Jose 'Joe' Ruiz (Dec 21, 2026)
# freezing_gui_app.py
# =======================================================
"""
Freezing GUI Demo (Single-Threaded Blocking Example)

Purpose:
    Demonstrates why running a long-running task directly on PyQt's main GUI
    thread freezes the application's event loop, preventing button clicks and
    label repaints from updating in real time (and potentially causing windows
    to terminate the unresponsive window).
"""

# Import modules
import sys
from time import sleep

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

class Window(QMainWindow):
    """
    Main application window demonstrating a blocked GUI event loop.
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        self.clicksCount = 0
        self.setupUi()


    def setupUi(self):
        """
        Set up the window layout, labels, buttons, and signal connections.
        """
        self.setWindowTitle("Freezing GUI")
        self.resize(300, 150)

        # Use central_widget instead of centralWidget to avoid shadowing
        # QMainWindow.centralWidget()
        self.central_Widget = QWidget()
        self.setCentralWidget(self.central_Widget)

        # Create and align status labels
        self.clicksLabel = QLabel("Counting: 0 clicks", self)
        self.clicksLabel.setAlignment(
            Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter
        )
        self.stepLabel = QLabel("Long-Running Step: 0")
        self.stepLabel.setAlignment(
            Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter
        )

        # Create buttons and connect their clicked signals to slots
        self.countBtn = QPushButton("Click me!", self)
        self.countBtn.clicked.connect(self.countClicks)
        self.longRunningBtn = QPushButton("Long-Running Task!", self)
        self.longRunningBtn.clicked.connect(self.runLongTask)

        # Arrange widgets vertically with a spacer separating the two sections
        layout = QVBoxLayout()
        layout.addWidget(self.clicksLabel)
        layout.addWidget(self.countBtn)
        layout.addStretch()
        layout.addWidget(self.stepLabel)
        layout.addWidget(self.longRunningBtn)
        self.central_Widget.setLayout(layout)


    def countClicks(self):
        """
        Increment and display the click counter whenever 'Click me!' is pressed.
        """
        self.clicksCount += 1
        self.clicksLabel.setText(f"Counting: {self.clicksCount} clicks")


    def reportProgress(self, n):
        """
        Update the progress label (visually blocked until the main thread is freed.)
        """
        self.stepLabel.setText(f"Long-Running Step: {n}")


    def runLongTask(self):
        """
        Simulate a 5-second blocking task on the main thread.

        Because sleep() halts the main event loop, queued clicks and UI repaints
        cannot process until all 5 iterations finish.
        """
        for i in range(5):
            sleep(1)
            self.reportProgress(i + 1)


# Main Entry Point
if __name__ == "__main__":
    app = QApplication(sys.argv)
    win = Window()
    win.show()
    sys.exit(app.exec())
