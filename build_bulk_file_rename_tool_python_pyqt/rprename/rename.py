# -----------------------------------------------------------------------------
# File: rprename/rename.py
# Project: Build a Bulk File Rename Tool With Python and PyQt
# Author: Jose "Joe" Ruiz
# Tutorial Credit: Leodanis Pozo Ramos (Real Python)
# Date: December 23, 2026
# -----------------------------------------------------------------------------

"""This module provides the Renamer class to rename multiple files."""

# Import time to add a brief pause so progress updates are visible in the GUI
import time

# Import Path for cross-platform file renaming and path construction
from pathlib import Path

# Import QObject and pyqtSignal from PyQt6 to emit progress updates across threads
from PyQt6.QtCore import QObject, pyqtSignal


class Renamer(QObject):
    """Worker object that renames files sequentially in a background thread."""

    # Define custom signals emitted during the renaming process
    progressed = pyqtSignal(int)
    renamedFile = pyqtSignal(Path)
    finished = pyqtSignal()

    def __init__(self, files, prefix):
        """Initializer."""
        # Initialize the QObject parent class
        super().__init__()

        # Store the tuple of target Path objects and the new filename prefix
        self._files = files
        self._prefix = prefix

    def renameFiles(self):
        """Rename each queued file using the given prefix and emit progress signals."""
        # Loop through each file starting at index 1 for sequential numbering
        for fileNumber, file in enumerate(self._files, 1):
            # Build the destination Path in the same parent folder with prefix + number + extension
            newFile = file.parent.joinpath(
                f"{self._prefix}{str(fileNumber)}{file.suffix}"
            )

            # Perform the actual filesystem rename
            file.rename(newFile)

            # Briefly pause so the user can see files move across lists (comment out for max speed)
            time.sleep(0.1)

            # Notify the main GUI thread of the current file count and new file path
            self.progressed.emit(fileNumber)
            self.renamedFile.emit(newFile)

        # Reset progress to 0 and signal that the batch is complete
        self.progressed.emit(0)
        self.finished.emit()

