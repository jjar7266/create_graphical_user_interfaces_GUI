# 🧩 Python and PyQt: Creating Menus, Toolbars, and Status Bars

[![Sponsor](https://img.shields.io/badge/Sponsor-❤️-red)](https://github.com/sponsors/jjar7266)

<a href="https://buymeacoffee.com/jjar7266" target="_blank">
  <img src="https://cdn.buymeacoffee.com/buttons/default-orange.png" alt="Buy Me A Coffee" height="41" width="174">
</a>


A desktop GUI project built while working through the
**Python and PyQt: Creating Menus, Toolbars, and Status Bars** tutorial
by Leodanis Pozo Ramos on RealPython.com.

This project explores how to build polished desktop interfaces in
PyQt6 using menu bars, toolbars, actions, context menus, keyboard
shortcuts, and status bars.

---

## 🎯 Concepts Covered

- Building menu bars, menus, submenus, and toolbars
- Using icons and resources in PyQt6 applications
- Creating and organizing `QAction` items with separators
- Adding widgets to toolbars and customizing toolbar layouts
- Building context (pop-up) menus via policies and event handling
- Connecting signals and slots to menu and toolbar actions
- Populating menus dynamically at runtime
- Defining keyboard shortcuts with key sequences and accelerators
- Creating status bars with temporary and permanent messages
- Adding help tips (`setStatusTip` and `setToolTip`) to user actions

---

## 🔄 Modernizing from PyQt5 to PyQt6

The original Real Python tutorial was written using **PyQt5**, so the scripts in this folder have been modernized to **PyQt6** with the following updates:

| Area | Original Tutorial (`PyQt5`) | Modernized Code (`PyQt6`) |
| :--- | :--- | :--- |
| **Package Imports** | `from PyQt5.QtWidgets import ...` | `from PyQt6.QtWidgets import ...` |
| **`QAction` Location** | `PyQt5.QtWidgets.QAction` | `PyQt6.QtGui.QAction` |
| **Scoped Enums** | `Qt.AlignHCenter`, `Qt.LeftToolBarArea`, `Qt.NoFocus`, `Qt.ActionsContextMenu`, `QKeySequence.Copy` | `Qt.AlignmentFlag.AlignHCenter`, `Qt.ToolBarArea.LeftToolBarArea`, `Qt.FocusPolicy.NoFocus`, `Qt.ContextMenuPolicy.ActionsContextMenu`, `QKeySequence.StandardKey.Copy` |
| **Icons & Resources** | `pyrcc5 -o qrc_resources.py resources.qrc` + `QIcon(":icon.svg")` | Direct loading via `pathlib.Path` (`QIcon(str(RESOURCES_DIR / "icon.svg"))`) since `pyrcc` was removed in PyQt6 |
| **Event Loop & Menus** | `app.exec_()`, `menu.exec_(...)` | `app.exec()`, `menu.exec(...)` |
| **Attribute & Type Safety** | `self.centralWidget = QLabel(...)`, `menuBar = self.menuBar()`, `self.statusBar()` | `self.central_widget = QLabel(...)` and `assert ... is not None` for Pylance `standard` type checking |

---

## 📁 Project Structure

```text
python_pyqt_menus_toolbars_status_bars/
│
├── resources/
│   ├── edit-copy.svg
│   ├── edit-cut.svg
│   ├── edit-paste.svg
│   ├── file-exit.svg
│   ├── file-new.svg
│   ├── file-open.svg
│   ├── file-save.svg
│   ├── help-content.svg
│   └── LICENSE.txt
│
├── actions_app.py                  # Creating QAction items and populating File, Edit, and Help menus
├── complete_menus_toolbars_app.py  # Full application with permanent status bar widget and action help tips
├── context_menu_policy_app.py      # Building a right-click context menu via Qt.ContextMenuPolicy
├── custom_toolbar_app.py           # Customizing toolbar properties with setMovable(False)
├── dynamic_menu_app.py             # Populating Open Recent submenu dynamically via aboutToShow & partial
├── menu_bar_app.py                 # Creating a QMenuBar with File, Edit, and Help menus
├── menu_icon_app.py                # Loading SVG icons into menus via pathlib.Path
├── README.md
├── sample_app.py                   # Starter QMainWindow application frame
├── separators_app.py               # Organizing menus and toolbars with addSeparator()
├── shortcuts_app.py                # Defining string and QKeySequence.StandardKey keyboard shortcuts
├── signals_and_slots_app.py        # Context menus with separators and connecting action signals & slots
├── status_bar_app.py               # Creating a QStatusBar and showing temporary status messages
├── submenus_and_toolbars_app.py    # Adding Find and Replace submenu and populating toolbars
├── toolbar_widget_app.py           # Embedding a QSpinBox widget inside the Edit toolbar
└── toolbars_app.py                 # Adding and docking File, Edit, and Help QToolBars
```

---

## 🚀 How to Run

1. Navigate into the project directory:
   ```powershell
   cd python_pyqt_menus_toolbars_status_bars
   ```

2. Create and activate a virtual environment:
   ```powershell
   uv venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install PyQt6:
   ```powershell
   uv pip install pyqt6
   ```

4. Run the completed application:
   ```powershell
   python complete_menus_toolbars_app.py
   ```

---

## ⚠️ Educational Disclaimer

This project was created by **Jose "Joe" Ruiz** as part of a
personal learning journey following tutorials by
**Leodanis Pozo Ramos** on [RealPython.com](https://realpython.com).

Code examples have been modernized for **PyQt6** and may include personal
modifications, refactoring, and extra experimentation beyond the original lesson.
