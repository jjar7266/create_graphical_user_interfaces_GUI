# 🪟 Building a Python GUI Application With Tkinter

[![Sponsor](https://img.shields.io/badge/Sponsor-❤️-red)](https://github.com/sponsors/jjar7266)

<a href="https://buymeacoffee.com/jjar7266" target="_blank">
  <img src="https://cdn.buymeacoffee.com/buttons/default-orange.png" alt="Buy Me A Coffee" height="41" width="174">
</a>

A desktop GUI project built while working through the
**Building a Python GUI Application With Tkinter** tutorial
on RealPython.com.

This project explores the fundamentals of creating graphical
user interfaces using Python's built-in `tkinter` library,
including windows, widgets, layout geometry managers, and
interactive event handling.

---

## 🎯 Concepts Covered

- Creating main application windows and setting titles
- Working with core widgets (`Label`, `Button`, `Entry`,
  `Text`, `Frame`)
- Organizing layouts with `.pack()`, `.place()`, and `.grid()`
- Configuring responsive resizing (`weight`, `minsize`,
  `sticky`, and padding)
- Handling user events with `command` callbacks and `.bind()`
- Building interactive mini-apps (`temperature_converter.py`
  and `text_editor.py`) using `tkinter.filedialog`

---

## 📁 Project Structure

```text
building_python_gui_app_tk/
│
├── Apps/
│   ├── temperature_converter.py            # Fahrenheit-to-Celsius converter app
│   └── text_editor.py                      # Simple Text Editor with Open/Save As
│
├── Coding_Exercises/
│   ├── coding_exercise_01.py               # Dynamic Label greeting window
│   ├── coding_exercise_02.py               # Bordered Frame with Label & Entry
│   ├── coding_exercise_03.py               # Responsive grid with minsize & sticky
│   ├── coding_exercise_04.py               # Counter app with commands & keypress bind
│   └── coding_exercise_05.py               # Fahrenheit-to-Celsius converter exercise
│
├── REPL_examples/
│   ├── repl_example_01.py                  # Colored Frame and .place() layout
│   ├── repl_example_02.py                  # Basic Tk window and Label
│   ├── repl_example_03.py                  # Label foreground/background colors
│   ├── repl_example_04.py                  # Label dimensions and fg/bg shorthand
│   ├── repl_example_05.py                  # Styled Button widget
│   ├── repl_example_06.py                  # Single-line Entry widget
│   ├── repl_example_07.py                  # Entry.get() with Button callback
│   ├── repl_example_08.py                  # Multiline Text widget & callbacks
│   └── repl_example_09.py                  # Grouping Labels in Frame containers
│
├── bind_example.py                         # Keyboard and mouse event binding
├── command_example.py                      # Counter app using Button command callbacks
├── frame_appearance.py                     # Frame border relief styles showcase
├── grid_geometry_manager.py                # Basic row and column .grid() layout
├── grid_geometry_manager_responsive.py     # Responsive .grid() with row/columnconfigure
├── grid_pack_pad_geometry_manager.py       # Grid padding vs. internal widget padding
├── grid_pad_geometry_manager.py            # Spacing grid cells with padx and pady
├── grid_sticky.py                          # Stretching widgets with sticky options
├── labels_in_grid_01.py                    # Basic Label placement in grid cells
├── labels_in_grid_02.py                    # Label alignment using sticky="n"
├── labels_in_grid_03.py                    # Directional alignment with sticky="ne"/"sw"
├── place_geometry_manager.py               # Absolute positioning with .place(x, y)
├── three_frames.py                         # Default vertical stacking with .pack()
├── three_frames_responsive.py              # Responsive resizing with fill and expand
├── three_frames_wide.py                    # Horizontal layout using side=tk.LEFT
├── three_frames_width.py                   # Horizontal expansion using fill=tk.X
├── save_point.md                           # Session progress log
└── README.md
```

---

## 🚀 How to Run

1. Navigate into the project directory:
   ```powershell
   cd building_python_gui_app_tk
   ```

2. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Run any Python script in the folder (or subfolders):
   ```powershell
   python your_script_name.py
   ```

---

## ⚠️ Educational Disclaimer

This project was created by **Jose "Joe" Ruiz** as part of a
personal learning journey following tutorials from
[RealPython.com](https://realpython.com).

Code examples may include personal modifications, refactoring,
and extra experimentation beyond the original lesson.
