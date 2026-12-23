# Build a Bulk File Rename Tool With Python and PyQt

Practice project and code examples for the Real Python tutorial
*Build a Bulk File Rename Tool With Python and PyQt* (Dec 16, 2026)
by Leodanis Pozo Ramos (updated from PyQt5 to PyQt6).

## Setup (Windows / PowerShell + uv)

1. Create and activate the virtual environment:

       uv venv
       .venv\Scripts\Activate.ps1

2. Install PyQt6 and type stubs:

       uv pip install PyQt6 PyQt6-stubs

3. Launch Qt Designer on demand (for editing `.ui` files):

       uvx --from pyside6-essentials pyside6-designer

4. Run the application:

       uv run python rprenamer.py

## PyQt6 & Pylance Notes (Translating From PyQt5 Tutorial)

- **PyQt6 Scoped Enums:** Unlike PyQt5, PyQt6 strictly requires explicit enum namespaces (`Class.EnumType.Member`), such as `Qt.AlignmentFlag.AlignCenter` or `QMessageBox.StandardButton.Ok`. `pyuic6` automatically generates scoped enums in compiled UI files, and all hand-written modules in `rprename/` follow the same structure.
- **Pylance Type Stubs:** Installing `PyQt6-stubs` resolves incomplete type hints in PyQt6's built-in `.pyi` stubs across the workspace without needing `# type: ignore`.
- **Attribute Name Shadowing:** Avoid naming custom instance attributes after built-in Qt methods (e.g., use `self._worker_thread` instead of `self._thread` so `QObject.thread()` is not shadowed).

## Project Structure

- `rprenamer.py` - Application entry point
- `rprename/` - Main application package
  - `__init__.py` - Package initialization
  - `app.py` - `QApplication` setup and main window launcher (`main()`)
  - `rename.py` - Background worker class for bulk file renaming (`pathlib` + `QThread`)
  - `views.py` - `Window` main GUI class inheriting from `QWidget` and `Ui_Window`
  - `ui/` - Qt Designer `.ui` layout and `pyuic6`-compiled `window.py` module
- `save_point.md` - Local learning progress and session notes (excluded from Git tracking)

## Tutorial Progress

- [x] Step 1: Build the Bulk File Rename Tool's GUI
- [x] Step 2: Create the PyQt Skeleton Application
- [x] Step 3: Rename Files With pathlib and PyQt Threads
- [x] Step 4: Update the GUI State According to the Renaming Progress

## Phase 2 / Next Steps TODO

- [ ] **Add support for additional file types:** Extend the `FILTERS` constant in `rprename/views.py` to support `.bmp`, `.docx`, `.xlsx`, and other common file extensions.
- [ ] **Generate date-based or random filename suffixes:** Offer suffix options using Python's `datetime` or `random` modules in addition to consecutive integer numbering.
- [ ] **Generate a standalone executable:** Package the application with `PyInstaller` so it can be shared and run on Windows without requiring a Python environment.
