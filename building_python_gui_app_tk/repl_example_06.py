# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (11/2026)
# repl_example_06.py
# =============================================================
# Create and style a single-line Tkinter Entry widget for user text input

import tkinter as tk

window = tk.Tk()

entry = tk.Entry(fg="yellow", bg="blue", width=50)
entry.pack()
window.mainloop()
