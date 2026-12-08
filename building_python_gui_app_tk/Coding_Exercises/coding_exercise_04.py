# =================================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# coding_exercise_04.py
# ==================================================================
# Wire Up Buttons With Command
"""
Finish a counter app so that its two buttons change the number
on screen.

Every Button widget has a command option that you assign a function to.
Whenever the button is clicked, Tkinter runs that function for you, with
no arguments. Assign command=increase and the button gets the function
itself, ready to run later. Assign command=increase() and Python runs
it immediately and hands the button whatever it returned. so clicking
does nothing.

Label widgets have no .get() method the way Entry widgets do, but you
can read and write the text a label shows with dictionary-style square
brackets, as in lbl_value["text"]. What comes back is a string, so it
needs int() on the way in and an f-string on the way out.

The window and its three widgets are already built. What's missing is
the two functions and the wiring that connects them to the buttons.

EXAMPLE:

Starting from 0, clicking + three times leaves lbl_value reading:

    Text
    3

clicking - once then brings it back down to 2.

REQUIREMENTS:
    - increase() should add one to the number showing in lbl_value
    - decrease() should take one off it
    - Both buttons should run their function through the command option
    - The count should carry on from wherever it is, so ten clicks
      of + move it up by ten
    - The label should still be showing a string afterwards
    - Bonus: count up when the user presses the + key on their
      keyboard as well
"""
# Solution

import tkinter as tk


def increase():
    """Add one to the count."""
    # Read the current text from lbl_value and convert it from a string to an integer
    value = int(lbl_value["text"])

    # Add 1 to the value and update the label text back to a formatted string
    lbl_value["text"] = f"{value + 1}"


def decrease():
    """Take one off the count."""
    # Read the current text from lbl_value and convert it from a string to an integer
    value = int(lbl_value["text"])

    # Subtract 1 from the value and update the label text back to a formatted string
    lbl_value["text"] = f"{value - 1}"


def handle_keypress(event):
    """Count up when the plus key is pressed."""
    # Check if the character typed by the user is the "+" key
    if event.char == "+":
        # Trigger the increase function to add 1 to the counter
        increase()

# Create the main application window
window = tk.Tk()

# Create the label starting at "0" and the "-" and "+" buttons wired to their functions
lbl_value = tk.Label(window, text="0")
btn_decrease = tk.Button(window, text="-", command=decrease)
btn_increase = tk.Button(window, text="+", command=increase)

# Arrange the widgets horizontally from left to right inside the window
btn_decrease.pack(side=tk.LEFT)
lbl_value.pack(side=tk.LEFT)
btn_increase.pack(side=tk.LEFT)

# Listen for any keyboard keypress in the window and pass the event to handle_keypress
window.bind("<Key>", handle_keypress)

# Start the Tkinter event loop to keep the window open and responsive
window.mainloop()


