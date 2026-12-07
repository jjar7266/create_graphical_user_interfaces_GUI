# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (11/2026)
# repl_example_03.py
# =============================================================
# Style a Tkinter Label widget with custom foreground
# and background colors

import tkinter as tk

window = tk.Tk()
label = tk.Label(
    text="Hello, Tkinter",
    foreground="yellow",
    background="green" # or use hexadecimal RGB values, example ("#34A2FE")
)
label.pack()
window.mainloop()
