# ======================================================
# https://realpython.com/
# COURSE: Use PyQt's QThread to Prevent Freezing GUIs
# Instructor: Leodanis Pozo Ramos (Dec 09, 2026)
# Student: Jose 'Joe' Ruiz (Dec 21, 2026)
# qthread_pool.py
# =======================================================

# Import modules
import logging
import random
import sys
import time

from PyQt6.QtCore import QRunnable, Qt, QThreadPool
from PyQt6.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

# Configure thread-safe logging.
# Avoid print() in multithreaded apps because simultaneous calls can jumble terminal output.
logging.basicConfig(format="%(message)s", level=logging.INFO)


# Step 1: Subclass QRunnable to define a pooled task for the thread pool.
# Note: QRunnable does NOT inherit from QObject, so it cannot emit signals directly.
class Runnable(QRunnable):

    def __init__(self, n: int):
        # Always initialize the parent QRunnable class first
        super().__init__()
        # Store an indentifier so we can tell each worker task apart in the logs
        self.n = n

    def run(self):
        """
        Long-running task executed automatically when a pooled thread picks up this runnable.
        """
        for i in range(5):
            logging.info(f"Working in thread {self.n}, step {i + 1}/5")
            # Sleep a random duration (0.7s to 2.5s) to simulate varying workloads
            time.sleep(random.randint(700, 2500) / 1000)


class Window(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("QThreadPool + QRunnable")
        self.resize(250, 150)

        # Named self.central_widget to avoid shadowing QMainWindow.centralWidget()
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        # Create and connect widgets
        self.label = QLabel("Hello, World!")
        self.label.setAlignment(
            Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignVCenter
        )

        countBtn = QPushButton("Click me!")
        # Trigger runTasks() on the main GUI thread when clicked
        countBtn.clicked.connect(self.runTasks)

        # Stack the label and button vertically inside the central widget
        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(countBtn)
        self.central_widget.setLayout(layout)

    def runTasks(self):
        # Access the application-wide global thread pool (managed automatically by Qt)
        pool = QThreadPool.globalInstance()
        # Narrow type from 'QThreadPool | None' to 'QThreadPool' so Pylance knows pool is valid
        assert pool is not None

        # Query the recommended max number of concurrent threads (usually based on CPU cores)
        threadCount = pool.maxThreadCount()
        self.label.setText(f"Running {threadCount} Threads")

        # Queue one runnable task per available thread in the pool
        for i in range(threadCount):
            # Step 2: Instantiate the QRunnable task
            runnable = Runnable(i)
            # Step 3: Hand the task to the pool to execute on an available thread
            pool.start(runnable)


# Main Entry Point
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Window()
    window.show()

    # Start the Qt event loop (keeps the GUI responsive while pooled threads work in the background)
    sys.exit(app.exec())
    
