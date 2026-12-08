# =================================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# repl_example_02.py
# ==================================================================
# Create a basic Tkinter window displaying a simple greeting Label

# Import modules
import tkinter as tk

window = tk.Tk()
greeting = tk.Label(text="Hello, Tkinter")
greeting.pack()
window.mainloop()


