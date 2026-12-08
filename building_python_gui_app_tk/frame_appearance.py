# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# frame_appearance.py
# =============================================================

# Demonstrate Tkinter Frame border styles using relief constants

# Import modules
import tkinter as tk
from typing import Literal

# Map display names to Tkinter's built-in relief constants
ReliefType = Literal["flat", "sunken", "raised", "groove", "ridge"]
border_effects: dict[str, ReliefType] = {
    "flat": tk.FLAT,
    "sunken": tk.SUNKEN,
    "raised": tk.RAISED,
    "groove": tk.GROOVE,
    "ridge": tk.RIDGE,
}

# Create the main application window
window = tk.Tk()

# Loop through each relief style and create a bordered Frame with a label
for relief_name, relief in border_effects.items():
    frame = tk.Frame(master=window, relief=relief, borderwidth=5)
    frame.pack(side=tk.LEFT)
    label = tk.Label(master=frame, text=relief_name)
    label.pack()

# Start the Tkinter event loop
window.mainloop()

