markdown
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
   pyuic6 -x ui/main_window.ui -o main_window_ui.py
   ```

## Project Structure

- `ui/` - Raw `.ui` XML layout files created in Qt Designer (`main_window.ui` and `find_replace.ui`)
- `ui/resources/` - Menu and toolbar PNG icons (along with `LICENSE.txt`)
- `main_window_ui.py` - Compiled main window UI module generated via `pyuic6` *(next step)*
- `app.py` - Main PyQt6 application integrating the main window and dynamic dialog *(next step)*
- `reference_notes.md` - Step-by-step Qt Designer reference notes and progress checklist
- `save_point.md` - Local learning progress and session notes (excluded from Git tracking)

## Current Progress

- [x] Set up `uv` virtual environment and install `PyQt6`
- [x] Design `ui/main_window.ui` in Qt Designer (menus, toolbar, central `QTextEdit`, status bar)
- [x] Copy icon assets into `ui/resources/` and assign action icons
- [x] Design `ui/find_replace.ui` in Qt Designer (grid/vertical/horizontal layouts, `Cancel` signal/slot, tab order, buddies)
- [ ] Compile `ui/main_window.ui` to `main_window_ui.py` with `pyuic6`
- [ ] Load `ui/find_replace.ui` dynamically and wire up actions in `app.py`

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
Use code with caution.
