# =================================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# coding_exercise_01.py
# ==================================================================
# Open Your First Tkinter Window
"""
Write a function build_greeting_window() that creates a window
with a greeting in it.

A window is an instance of Tkinter's Tk class, and the text you
put inside it is a Label widget. Creating a label isn't enough to
make it appear, though. You also have to hand it to a geometry
manager with .pack(), which sizes the window around the widgets
you place in it.

# EXAMPLES:

Python

    window = build_greeting_window("Real Python")
    window.mainloop()

The window that opens holds a single line of text:

    Text

    Hello, Real Python!

REQUIREMENTS:
  - build_greeting_window() should take a name and return
    the window it built
  - The window should hold one Label widget
  - The label should greet the name, as in Hello, Real Python!
  - The label should be handed to a geometry manager so that
    it shows up
  - Starting the event loop should be left to whoever calls
    the function
"""
# Solution
import tkinter as tk

def build_greeting_window(name):
    """Build a window that greets name."""
    window = tk.Tk()
    greeting = tk.Label(master=window, text=f"Hello, {name}!")
    greeting.pack()
    return window

if __name__ == "__main__":
    build_greeting_window("Real Python").mainloop()

