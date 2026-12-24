# How to Build a Python GUI Application With wxPython

Practice project and code examples for the Real Python tutorial
*How to Build a Python GUI Application With wxPython* (Oct 31, 2026)
by Mike Driscoll.

## Setup (Windows / PowerShell + uv)

1. Create and activate the virtual environment:

       uv venv
       .venv\Scripts\Activate.ps1

2. Install wxPython and eyeD3:

       uv pip install wxPython eyeD3

3. Run scripts:

       uv run python <script_name>.py

## Project Structure

- `01_hello_wx.py` - Step 1 skeleton app using `wx.Frame`, `wx.Panel`, and absolute widget positioning
- `02_widgets_and_sizer.py` - Dynamic layout with `wx.TextCtrl`, `wx.Button`, and vertical `wx.BoxSizer`
- `03_adding_events.py` - Interactive button click handling with `wx.EVT_BUTTON` and `.GetValue()`
- `mp3_tag_editor_01.py` - MP3 Tag Editor (Part 1): `Mp3Panel` and `Mp3Frame` UI skeleton with report-style `wx.ListCtrl`
- `mp3_tag_editor_02.py` - MP3 Tag Editor (Part 2): Added `File -> Open Folder` menu bar and `wx.DirDialog`
- `mp3_tag_editor_03.py` - MP3 Tag Editor (Part 3): Complete ID3 metadata viewer and editor (`Artist`, `Album`, `Title`, `Year`) using `eyeD3` and modal `EditDialog`
- `README.md` - Project setup, structure, and tutorial progress
- `.gitignore` - Excludes `.venv/`, `__pycache__/`, and `save_point.md`
- `save_point.md` - Local learning progress and session notes (excluded from Git tracking)

## Tutorial Progress

- [x] Installing wxPython (`4.4.0`)
- [x] Creating a Skeleton Application (`01_hello_wx.py`)
- [x] Working With Widgets & Sizers (`02_widgets_and_sizer.py`)
- [x] Adding Events (`03_adding_events.py`)
- [x] Creating a Working Application: MP3 Tag Editor (`mp3_tag_editor_01.py` – `mp3_tag_editor_03.py`)
