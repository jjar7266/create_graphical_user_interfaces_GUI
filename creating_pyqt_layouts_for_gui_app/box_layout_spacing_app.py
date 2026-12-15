# =============================================================
# https://realpython.com
# Course: Creating PyQt Layouts for GUI Applications
# Instructor: Christian Koch (Feb 2021)
# Coded by: Jose "Joe" Ruiz (12/2026)
# box_layout_spacing_app.py
# =============================================================
# Controlling Space in BoxLayouts (addStretch, addSpacing, insertSpacing)

# Standard library imports
import sys

# Third-party PyQt6 imports
from PyQt6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class Window(QWidget):
    """
    Main window demonstrating vertical widget arrangement with QVBoxLayout.
    """

    def __init__(self):
        """
        Initialize the window, set dimensions, and stack buttons vertically.
        """
        super().__init__()
        self.setWindowTitle("Controlling Space in BoxLayouts")
        self.resize(750, 280)

        # Outer horizontal layout holding the three vertical spacing demos side-by-side
        main_layout = QHBoxLayout()

        # Example 1: Dynamic stretchable space at the bottom via addStretch()
        stretch_layout = QVBoxLayout()
        stretch_layout.addWidget(QLabel("1. addStretch()"))
        stretch_layout.addWidget(QPushButton("Top"))
        stretch_layout.addWidget(QPushButton("Center"))
        stretch_layout.addWidget(QPushButton("Bottom"))
        stretch_layout.addStretch()

        # Example 2: Fixed 100px spacer appended after Bottom via addSpacing(100)
        add_spacing_layout = QVBoxLayout()
        add_spacing_layout.addWidget(QLabel("2. addSpacing(100)"))
        add_spacing_layout.addWidget(QPushButton("Top"))
        add_spacing_layout.addWidget(QPushButton("Center"))
        add_spacing_layout.addWidget(QPushButton("Bottom"))
        add_spacing_layout.addSpacing(100)

        # Example 3: Fixed 100px spacer inserted at index 1 via insertSpacing(1, 100)
        insert_spacing_layout = QVBoxLayout()
        insert_spacing_layout.addWidget(QLabel("3. insertSpacing(2, 100)"))
        insert_spacing_layout.addWidget(QPushButton("Top"))
        insert_spacing_layout.addWidget(QPushButton("Center"))
        insert_spacing_layout.addWidget(QPushButton("Bottom"))
        # Index 2 places the 100px gap right between "Top" (index 1) and "center" (index 3)
        insert_spacing_layout.insertSpacing(2, 100)

        # Add all three demo columns to the main layout
        main_layout.addLayout(stretch_layout)
        main_layout.addLayout(add_spacing_layout)
        main_layout.addLayout(insert_spacing_layout)

        # Apply the combined layout to the parent QWidget window
        self.setLayout(main_layout)



# Main entry point
if __name__ == "__main__":

    # Create the QApplication instance
    app = QApplication(sys.argv)

    # Instantiate and display the main application window
    window = Window()
    window.show()

    # Start the Qt event loop and cleanly exit Python when the window closes
    sys.exit(app.exec())




