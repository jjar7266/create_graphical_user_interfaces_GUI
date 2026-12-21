# ======================================================
# https://realpython.com/
# COURSE: Use PyQt's QThread to Prevent Freezing GUIs
# Instructor: Leodanis Pozo Ramos (Dec 09, 2026)
# Student: Jose 'Joe' Ruiz (Dec 21, 2026)
# responsive_gui_app.py
# =======================================================
"""
Responsive GUI Demo (Multithreaded QObject + QThread Example)

Purpose:
    Prevents the main GUI event loop from freezing during a 5-second task by
    moving a QObject worker onto a dedicated QThread and communicating progress
    and completion safely through Qt signals and slots.
"""

# Import modules
import sys
from time import sleep

from PyQt6.QtCore import QObject, Qt, QThread, pyqtSignal
from PyQt6.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


# Step 1: Create a worker class by subclassing QObject
class Worker(QObject):
    """
    Background worker that executes the long-running task off the GUI thread.
    """

    # Signals must be defined as class attributes on a QObject subclass
    finished = pyqtSignal()      # Emitted with no payload when the task completes
    progress = pyqtSignal(int)   # Emitted with the current step number (int)

    def run(self):
        """
        Execute the 5-second task and emit progress updates to the main thread.
        """
        for i in range(5):
            sleep(1)
            # Emit the current step instead of touching GUI widgets directly
            self.progress.emit(i + 1)
        self.finished.emit()


class Window(QMainWindow):
    """
    Main application window that stays responsive while worker runs in q QThread.
    """

    def __init__(self, parent=None):
        super().__init__(parent)
        self.clicksCount = 0
        self.setupUI()


    def setupUI(self):
        """
        Set up the window layout, labels, buttons, and signals connections.
        """
        self.setWindowTitle("Responsive GUI")
        self.resize(300, 150)

        # Use central_widget instead of centralWidget to avoid shadowing QMainWindow.centralWidget()
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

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
        self.central_widget.setLayout(layout)

    def countClicks(self):
        """
        Increment and display the click counter on the main GUI thread.
        """
        self.clicksCount += 1
        self.clicksLabel.setText(f"Counting: {self.clicksCount} clicks")


    def reportProgress(self, n):
        """
        Slot on the main GUI thread that safely updates the progress label.
        """
        self.stepLabel.setText(f"Long-Running Step: {n}")


    def runLongTask(self):
        """
        Launch the worker inside a separate QThread so the GUI stays responsive.
        """
        # Step 2: Create a QThread instance (stored on self to prevent garbage collection)
        self.worker_thread = QThread()

        # Step 3: Create a parentless Worker instance (objects with parents cannot move threads)
        self.worker = Worker()

        # Step 4: Move the worker Object into the background thread
        self.worker.moveToThread(self.worker_thread)

        # Step 5: Connect signals and slots for thread lifecycle and UI updates
        self.worker_thread.started.connect(self.worker.run)
        self.worker.finished.connect(self.worker_thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.worker_thread.finished.connect(self.worker_thread.deleteLater)
        self.worker.progress.connect(self.reportProgress)

        # Step 6: Start the background thread
        self.worker_thread.start()

        # Final UI safeguards
        self.longRunningBtn.setEnabled(False)
        self.worker_thread.finished.connect(
            lambda: self.longRunningBtn.setEnabled(True)
        )
        self.worker_thread.finished.connect(
            lambda: self.stepLabel.setText("Long-Running Step: 0")
        )


# Main Entry Point
if __name__ == "__main__":

    app = QApplication(sys.argv)
    win = Window()
    win.show()
    sys.exit(app.exec())



