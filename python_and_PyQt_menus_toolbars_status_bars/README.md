# 🧩 Python and PyQt: Creating Menus, Toolbars, and Status Bars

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
- Adding help tips to user actions

---

## 🔄 Modernizing from PyQt5 to PyQt6

The original Real Python tutorial was written using **PyQt5**, so the scripts in this folder have been modernized to **PyQt6** with the following updates:

| Area | Original Tutorial (`PyQt5`) | Modernized Code (`PyQt6`) |
| :--- | :--- | :--- |
| **Package Imports** | `from PyQt5.QtWidgets import ...` | `from PyQt6.QtWidgets import ...` |
| **`QAction` Location** | `PyQt5.QtWidgets.QAction` | `PyQt6.QtGui.QAction` |
| **Scoped Enums** | `Qt.AlignHCenter \| Qt.AlignVCenter` | `Qt.AlignmentFlag.AlignHCenter \| Qt.AlignmentFlag.AlignVCenter` |
| **Event Loop Call** | `sys.exit(app.exec_())` | `sys.exit(app.exec())` |
| **Attribute Naming** | `self.centralWidget = QLabel(...)` | `self.central_widget = QLabel(...)` *(avoids shadowing `QMainWindow.centralWidget()` in VS Code/Pylance)* |

---

## 📁 Project Structure

```text
python_pyqt_menus_toolbars_status_bars/
│
└── README.md
```

*(Scripts and resources will be added here as each lesson section is completed.)*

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

4. Run any Python script in the folder:
   ```powershell
   python your_script_name.py
   ```

---

## ⚠️ Educational Disclaimer

This project was created by **Jose "Joe" Ruiz** as part of a
personal learning journey following tutorials by
**Leodanis Pozo Ramos** on [RealPython.com](https://realpython.com).

Code examples have been modernized for **PyQt6** and may include personal
modifications, refactoring, and extra experimentation beyond the original lesson.
