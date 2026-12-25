# Build Cross-Platform GUI Apps With Kivy

Practice project and code examples for the Real Python video course
*Build Cross-Platform GUI Apps With Kivy* by Darren Jones (14 Lessons).

> **Note:** Packaging lessons (Windows, macOS, Linux, Android, and iOS) were followed along for reference only—no standalone platform installers or mobile packages are built in this repository.

## Setup (Windows / PowerShell + uv)

1. Create and activate the virtual environment:

       uv venv
       .venv\Scripts\Activate.ps1

2. Install Kivy:

       uv pip install kivy

3. Run scripts:

       uv run python <script_name>.py

## Project Structure

- `README.md` - Project setup, structure, and course progress
- `.gitignore` - Excludes `.venv/`, `__pycache__/`, and `save_point.md`
- `save_point.md` - Local learning progress and session notes (excluded from Git tracking)
- `images/` - Image assets used in Kivy widget examples (`real_python.png`)
- `Exercises/` - Course coding exercises (`01_coding_exercise.py`, `02_coding_exercise.py`)
- `hello_world.py` - Basic Kivy `App` displaying a scaled `Label` widget
- `display_image.py` - Displaying a local image asset using `Image` and `pathlib`
- `multiple_buttons.py` - Horizontal `BoxLayout` with randomized RGBA buttons and `.bind()` events
- `kv_example.py` - Minimal `ButtonApp` demonstrating automatic `.kv` file loading
- `button.kv` - KV language layout and event rules paired with `kv_example.py`
- `calculator.py` - Full Kivy calculator app with color-coded high-visibility operator buttons

## Course Progress

- [x] Lesson 1: Build Cross-Platform GUI Apps With Kivy (Overview)
- [x] Lesson 2: Installing Kivy
- [x] Lesson 3: Creating a Basic Kivy App
- [x] Lesson 4: Working With Widgets
- [x] Lesson 5: Displaying Images
- [x] Lesson 6: Laying Out the UI
- [x] Lesson 7: Adding Events (and Coding Exercise 1)
- [x] Lesson 8: Using the KV Language
- [x] Calculator App & Coding Exercise 2 (`calculator.py`, `02_coding_exercise.py`)
- [x] Packaging & Wrap-Up Lessons (Followed along only — no packaging builds)
