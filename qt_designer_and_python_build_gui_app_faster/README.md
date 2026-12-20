# Qt Designer and Python: Build Your GUI Applications Faster

Practice project and code examples for the Real Python tutorial
[Qt Designer and Python: Build Your GUI Applications Faster](https://realpython.com)
by Leodanis Pozo Ramos.

## Setup (Windows / PowerShell + uv)

1. Create and activate the virtual environment:
   ```powershell
   uv venv
   .venv\Scripts\Activate.ps1
   ```
2. Install PyQt6:
   ```powershell
   uv pip install PyQt6
   ```
3. Launch Qt Designer (via `uvx` without adding `PySide6` to your `.venv`):
   ```powershell
   uvx --from pyside6-essentials pyside6-designer
   ```
4. Compile `.ui` files to Python modules using `pyuic6`:
   ```powershell
   pyuic6 -x ui/main_window.ui -o main_window_ui.py
   ```

## Project Structure

- `ui/` — Raw `.ui` XML layout files created in Qt Designer
- `main_window_ui.py` — Compiled main window UI module generated via `pyuic6`
- `dialog_ui.py` — Compiled dialog UI module generated via `pyuic6`
- `app.py` — Main PyQt6 application integrating the main window and dialog
