"""Calculator application wiring Python logic to Qt Designer's calculator.ui."""

from functools import partial
import sys

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QSizePolicy

from calculator_ui import Ui_MainWindow

ERROR_MSG = "ERROR"


class CalculatorWindow(QMainWindow, Ui_MainWindow):
    """Main calculator window combining Ui_MainWindow with evaluation logic."""

    def __init__(self, parent=None):
        super().__init__(parent)
        self.setupUi(self)
        self.setWindowTitle("Calculator")
        self.resize(360, 440)

        # Configure the QLineEdit display with a larger, readable calculator font
        self.lineEdit.setReadOnly(True)
        self.lineEdit.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.lineEdit.setFixedHeight(55)
        self.lineEdit.setFont(QFont("Segoe UI", 20, QFont.Weight.Bold))

        self.styleButtons()
        self.connectSignalsSlots()

    def styleButtons(self):
        """Make every calculator button larger, taller, and easier to read."""
        button_font = QFont("Segoe UI", 14, QFont.Weight.Bold)
        for button in self.findChildren(QPushButton):
            button.setFont(button_font)
            button.setMinimumSize(56, 48)
            button.setSizePolicy(
                QSizePolicy.Policy.Expanding,
                QSizePolicy.Policy.Expanding,
            )

    def connectSignalsSlots(self):
        """Connect every QPushButton by its visible label text."""
        for button in self.findChildren(QPushButton):
            label = button.text()
            if label == "C":
                button.clicked.connect(self.clearDisplay)
            elif label == "=":
                button.clicked.connect(self.calculateResult)
            else:
                button.clicked.connect(partial(self.buildExpression, label))

    def buildExpression(self, sub_exp):
        """Append the clicked button's character to the current expression."""
        if self.lineEdit.text() == ERROR_MSG:
            self.clearDisplay()

        # Convert '%' to '/100' so percentage expressions evaluate cleanly
        token = "/100" if sub_exp == "%" else sub_exp
        expression = self.lineEdit.text() + token
        self.lineEdit.setText(expression)

    def calculateResult(self):
        """Evaluate the math expression in the display and show the result."""
        expression = self.lineEdit.text()
        if not expression:
            return
        try:
            # Restrict builtins so eval only evaluates basic math expressions
            result = str(eval(expression, {"__builtins__": None}, {}))
        except Exception:
            result = ERROR_MSG
        self.lineEdit.setText(result)

    def clearDisplay(self):
        """Reset the calculator display."""
        self.lineEdit.setText("")


def main():
    """Launch the Calculator application."""
    app = QApplication(sys.argv)
    win = CalculatorWindow()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
