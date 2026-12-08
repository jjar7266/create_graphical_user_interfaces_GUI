# =================================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# coding_exercise_02.py
# ==================================================================
# Group Widgets in a Frame
"""
Write a function build_labeled_field() that builds a bordered
frame holding a prompt and a text box.

A Frame widget is a container for other widgets. You assign a
widget to a frame by passing the frame as that widget's master,
and everything assigned to a frame travels with it when the
frame moves. Frames can carry a border too: relief picks the
border style, and borderwidth sets how thick it is in pixels.

EXAMPLES:

Python

    window = tk.Tk()
    field = build_labeled_field(window, "Name")
    field.pack()
    window.mainloop()

The fame that comes back holds the prompt next to an empty
text box, ringed by a ridged border.

REQUIREMENTS:
    - build_labeled_field() should take a window and a
      prompt, and return the frame it built
    - The frame should belong to the window it was given
    - The frame should have a ridged border 3 pixels thick
    - The frame should hold a label showing the prompt and an
      Entry for typing into
    - Both widgets should belong to the frame rather than to
      the window
    - Both widgets should be placed so that they show up
    - Bonus: sit the two widgets side by side, with the prompt on
      the left
"""
# Solution

import tkinter as tk


def build_labeled_field(window, prompt):
    """Build a bordered frame holding a prompt and a text box."""

    # Create a Frame attached to the given window with a 3px ridged border
    frame = tk.Frame(master=window, relief=tk.RIDGE, borderwidth=3)

    # Create the prompt Label and Entry input assigned to the Frame
    label = tk.Label(master=frame, text=prompt)
    entry = tk.Entry(master=frame)

    # Pack both widgets side by side on the Left so they appear horizontally
    label.pack(side=tk.LEFT)
    entry.pack(side=tk.LEFT)

    return frame


if __name__ == "__main__":
    window = tk.Tk()
    build_labeled_field(window, "Name").pack()
    window.mainloop()
