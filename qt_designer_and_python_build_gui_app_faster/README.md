# Qt Designer and Python: Build Your GUI Applications Faster

Practice project and code examples for the Real Python tutorial
*Qt Designer and Python: Build Your GUI Applications Faster*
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
   pyuic6 -o main_window_ui.py ui/main_window.ui
   pyuic6 -o calculator_ui.py ui/calculator.ui
   ```

5. Run the applications:
   ```powershell
   python app.py
   python calculator_app.py
   ```

## Project Structure

- `ui/` - Raw `.ui` XML layout files (`main_window.ui`, `find_replace.ui`, and `calculator.ui`)
- `ui/resources/` - Menu and toolbar PNG icons (along with `LICENSE.txt`)
- `main_window_ui.py` - Compiled Sample Editor main window UI module generated via `pyuic6`
- `app.py` - Sample Editor PyQt6 application integrating `Ui_MainWindow` and dynamically loaded `find_replace.ui`
- `calculator_ui.py` - Compiled Calculator UI module demonstrating compound layouts (`QGridLayout` inside `QVBoxLayout`)
- `calculator_app.py` - Calculator PyQt6 application wiring button signals to expression evaluation
- `save_point.md` - Local learning progress and session notes (excluded from Git tracking)

## Completed Milestones

- [x] Set up `uv` virtual environment and install `PyQt6`
- [x] Build `ui/main_window.ui` (File/Open Recent/Edit/Help menus, toolbar, central `QTextEdit`, status bar)
- [x] Assign action icons from `ui/resources/`
- [x] Build `ui/find_replace.ui` (grid/vertical/horizontal layouts, `Cancel` signal/slot, tab order, buddies)
- [x] Compile `ui/main_window.ui` to `main_window_ui.py` and wire up `app.py`
- [x] Build compound-layout practice `ui/calculator.ui`, compile `calculator_ui.py`, and wire up `calculator_app.py`

## Learning Approach & Repository Purpose

This repository serves as a personal learning resource and future
reference for working with Qt Designer and Python.

The primary goal is not simply to complete the Real Python tutorial,
but to understand the concepts well enough to apply them independently
in future GUI applications.

### Following the Tutorial

- Follow the instructor's lessons and original teaching objectives.
- Work through the examples using Qt Designer and Python.
- Explore the visual design tools, widgets, layouts, and signals.
- Understand how Qt Designer interfaces integrate with Python code.

### Additional Practice and Examples

The tutorial provides a foundation, but additional practice files
may be created whenever a concept requires further exploration.

These additional examples are intended to:

- Reinforce concepts introduced throughout the tutorial.
- Provide hands-on experience beyond the supplied resources.
- Demonstrate individual features in smaller, focused examples.
- Make it easier to revisit and understand specific concepts later.

Additional exercises and files will be created as needed rather
than introducing unnecessary complexity.

### Code Documentation

Python examples should include clear, meaningful comments explaining:

- The purpose of the program.
- Important classes, methods, and functions.
- How widgets, layouts, signals, and slots work together.
- Any important implementation details worth remembering.

The goal is to make the code understandable without needing
to revisit the original tutorial.

### Progress Tracking and Version Control

- Maintain `save_point.md` to document learning progress.
- Update the README as the project develops.
- Use meaningful Git commits to preserve completed work.
- Document important discoveries and lessons learned.
- Keep the repository organized for future reference.

### Long-Term Goal

Build a personal reference library of Qt Designer and Python
examples that can be revisited, studied, and reused when
developing future GUI applications.

The emphasis is on understanding, experimentation, and
long-term knowledge retention rather than simply completing
the tutorial.
