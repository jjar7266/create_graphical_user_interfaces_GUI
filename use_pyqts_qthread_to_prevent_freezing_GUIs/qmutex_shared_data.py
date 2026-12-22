# ======================================================
# https://realpython.com/
# COURSE: Use PyQt's QThread to Prevent Freezing GUIs
# Instructor: Leodanis Pozo Ramos (Dec 09, 2026)
# Student: Jose 'Joe' Ruiz (Dec 21, 2026)
# qmutex_shared_data.py
# =======================================================

# Import modules
import logging
import random
import sys
from time import sleep

from PyQt6.QtCore import QMutex, QObject, QThread, pyqtSignal
from PyQt6.QtWidgets import (
    QApplication,
    QLabel,
    QMainWindow,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

# Configure thread-safe logging instead of print() so concurrent log lines don't collide
logging.basicConfig(format="%(message)s", level=logging.INFO)

# Shared global state accessed by multiple worker threads
balance = 100.00

# QMutex acts as a lock so only one thread can read/modify 'balance' at a time
mutex = QMutex()


class AccountManager(QObject):
    # Signal emitted when this withdrawal task finishes so the thread can clean up
    finished = pyqtSignal()
    # Signal emitted after 'balance' changes so the main GUI thread updates the label
    updatedBalance = pyqtSignal()

    def withdraw(self, person: str, amount: float):
        """
        Safely check and deduct funds from the shared account balance.
        """
        logging.info("%s wants to withdraw $%.2f...", person, amount)
        global balance

        # Acquire the mutex lock: any other thread calling .lock()
        # waits here until .unlock() runs
        mutex.lock()
        if balance - amount >= 0:
            # Simulate processing delay (without QMutex, a second thread could
            # read the old balance here)
            sleep(1)
            balance -= amount
            logging.info("-$%.2f accepted", amount)
        else:
            logging.info("-$%.2f rejected", amount)

        logging.info("===Balance===: $%.2f", balance)
        # Notify the main thread to refresh the UI label while the balance is
        # still locked/consistent
        self.updatedBalance.emit()
        # Release the lock so the waiting thread can now check the updated balance.
        mutex.unlock()

        # Signal that this worker is done so its QThread can quit and schedule deletion
        self.finished.emit()


class Window(QMainWindow):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi()
        # Keep references to active QThreads (and workers) so Python doesn't
        # garbage-collect them early
        self.threads = []

    def setupUi(self):
        self.setWindowTitle("Account Manager")
        self.resize(200, 150)

        # Avoid shadowing built-in QMainWindow.centralWidget()
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        button = QPushButton("Withdraw Money!")
        button.clicked.connect(self.startThreads)

        self.balanceLabel = QLabel(f"Current Balance: ${balance:,.2f}")

        layout = QVBoxLayout()
        layout.addWidget(self.balanceLabel)
        layout.addWidget(button)
        self.central_widget.setLayout(layout)

    def createThread(self, person: str, amount: float) -> QThread:
        """
        Create a dedicated QThread and AccountManger worker for one withdrawal.
        """
        thread = QThread()
        worker = AccountManager()
        # Keep a reference on the thread so Python doesn't garbage-collect
        # 'worker' after createThread() returns
        thread.worker = worker  # type: ignore[attr-defined]
        worker.moveToThread(thread)

        # Start the withdrawal with arguments once the thread's event loop starts
        thread.started.connect(lambda: worker.withdraw(person, amount))
        # Update the GUI safely on the main thread when the worker emits updatedBalance
        worker.updatedBalance.connect(self.updateBalance)

        # Standard Qt cleanup chain: quit thread -> delete worker -> delete thread
        worker.finished.connect(thread.quit)
        worker.finished.connect(worker.deleteLater)
        thread.finished.connect(thread.deleteLater)
        return thread

    def updateBalance(self):
        """
        Slot executed on the main GUI thread to display the lastest balance.
        """
        self.balanceLabel.setText(f"Current Balance: ${balance:,.2f}")

    def startThreads(self):
        """
        Launch two concurrent withdrawal threads (Alice and Bob) on button click.
        """
        self.threads.clear()
        people = {
            "Alice": random.randint(100, 10000) / 100,
            "Bob": random.randint(100, 10000) / 100,
        }
        self.threads = [
            self.createThread(person, amount)
            for person, amount in people.items()
        ]
        for thread in self.threads:
            thread.start()


# Main Entry Point
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = Window()
    window.show()
    sys.exit(app.exec())
    



