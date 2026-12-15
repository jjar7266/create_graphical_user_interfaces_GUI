# 📐 Creating PyQt Layouts for GUI Applications

[![Sponsor](https://img.shields.io/badge/Sponsor-❤️-red)](https://github.com/sponsors/jjar7266)

<a href="https://buymeacoffee.com/jjar7266" target="_blank">
  <img src="https://cdn.buymeacoffee.com/buttons/default-orange.png" alt="Buy Me A Coffee" height="41" width="174">
</a>

A desktop GUI project built while working through the
**Creating PyQt Layouts for GUI Applications** video course
by Christian Koch on RealPython.com (12 Lessons, 1h 9m).

✅ **Course Status: Completed (12/2026)**

This project explores how to arrange widgets cleanly and responsively in
PyQt6 using horizontal, vertical, grid, form, nested, stacked, and tabbed layouts.

---

## 🎯 Concepts Covered

- Understanding PyQt layout managers and widget sizing
- Creating horizontal (`QHBoxLayout`) and vertical (`QVBoxLayout`) layouts
- Building basic and advanced grid layouts (`QGridLayout`)
- Arranging input fields with form layouts (`QFormLayout`)
- Controlling spacing, margins, and stretch factors
- Nesting multiple layouts inside a single window or dialog
- Building multipage interfaces with `QStackedLayout`
- Building tabbed interfaces with `QTabWidget`
- Organizing complex user interfaces into reusable layout structures

---

## 🔄 Modernizing from PyQt5 to PyQt6

The course videos demonstrate **PyQt5**, so the scripts in this folder have been modernized to **PyQt6**:

| Area | Course Video (`PyQt5`) | Modernized Code (`PyQt6`) |
| :--- | :--- | :--- |
| **Package Imports** | `from PyQt5.QtWidgets import ...` | `from PyQt6.QtWidgets import ...` |
| **Scoped Enums** | `Qt.AlignCenter`, `QTabWidget.North` | `Qt.AlignmentFlag.AlignCenter`, `QTabWidget.TabPosition.North` |
| **Event Loop Call** | `sys.exit(app.exec_())` | `sys.exit(app.exec())` |

---

## 📁 Project Structure

```text
creating_pyqt_layouts_gui_apps/
│
├── advanced_grid_layout_app.py      # Spanning rows and columns in QGridLayout
├── box_layout_spacing_app.py        # Comparing addStretch(), addSpacing(), and insertSpacing() in QVBoxLayout
├── form_layout_app.py               # Building two-column label-and-field forms with QFormLayout
├── grid_layout_app.py               # Arranging widgets in a 3x3 row-column grid using QGridLayout
├── grid_layout_spacing_app.py       # Controlling horizontal and vertical spacing in QGridLayout
├── horizontal_layout_app.py         # Arranging buttons horizontally with stretch factors using QHBoxLayout
├── nesting_layout_app.py            # Nesting QFormLayout and QVBoxLayout inside an outer QVBoxLayout
├── qstacked_layout_app.py           # Switching between multipage QFormLayout views via QComboBox
├── qtab_layout_app.py               # Building a multipage tabbed interface with QTabWidget
├── README.md
└── vertical_layout_app.py           # Stacking buttons vertically using QVBoxLayout
```

---

## ✅ Course Completion Summary

Completed all lessons in **Creating PyQt Layouts for GUI Applications**:

- QHBoxLayout
- QVBoxLayout
- QGridLayout
- Advanced Grid Layouts
- QFormLayout
- Layout Spacing and Stretch Factors
- Nested Layouts
- QStackedLayout
- QTabWidget
- Layout Organization Best Practices

All examples were tested and modernized for **PyQt6**.

---

## 🚀 How to Run

1. Navigate into the project directory:

```powershell
cd creating_pyqt_layouts_gui_apps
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
python qtab_layout_app.py
```

---

## ⚠️ Educational Disclaimer

This project was created by **Jose "Joe" Ruiz** as part of a
personal learning journey following courses by
**Christian Koch** on RealPython.com.

Code examples have been modernized for **PyQt6** and may include personal
modifications, refactoring, and extra experimentation beyond the original lessons.
