# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (11/2026)
# repl_example_04.py
# =============================================================
# Customize a Label widget's dimensions (in text units) and shorhand colors

import tkinter as tk

window = tk.Tk()
label = tk.Label(
    text="Hello, Tkinter",
    fg="red",
    bg="blue",
    width=10,
    height=10
)
label.pack()
window.mainloop()

