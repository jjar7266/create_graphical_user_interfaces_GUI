# =================================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# coding_exercise_05.py
# ==================================================================
# Convert Fahrenheit to Celsius
"""
Finish the temperature converter so that clicking the button
turns Fahrenheit into Celsius.

The window is already built: a text box for the reading, a button,
and a label for the result. The button is wired to fahrenheit_to_celsius()
too, so all that's missing is the work it does.

Tkinter calls that function with no arguments, so it can't be handed
the reading and it has nowhere to return an answer to. Instead it fetches
what it needs and delivers its result by changing a widget. ent_temperature.get()
hands you whatever the user typed as a string, and lbl_result["text"] is the text
the result label shows.

Both of those widgets are created further down the file, below the function
that uses them. That's fine, because Python looks a name up when the function
runs rather than when it's written, and by then the whole script has loaded.

The formula is:

    Python

    celsius = (5 / 9) * (fahrenheit - 32)


The result starts out showing the Celsius symbol, ℃, which Python can
also spell out by names as "\N{DEGREE CELSIUS}" if you'd rather not
paste the character.

EXAMPLE:

With 72 typed into the box, clicking the button leaves lbl_result reading:

    Text

    22.22 ℃

REQUIREMENTS:
    - Read the reading out of ent_temperature and show the
      result in lbl_result
    - Convert the reading from Fahrenheit to Celsius
    - Round the result to two decimal places
    - Keep the Celsius symbol on the end
    - Bonus: clicking with an empty box should leave the result
      alone rather than raising an error
"""
# Solution

import tkinter as tk


def fahrenheit_to_celsius():
    """Read the temperature, convert it, and show the result."""

    # Fetch the text entered by the user from the Entry widget
    fahrenheit = ent_temperature.get()

    # Exit early without changing the result label if the box is empty or whitespace
    if not fahrenheit.strip():
        return

    # Convert the Fahrenheit string to a float and calculate the Celsius value
    celsius = (5 / 9) * (float(fahrenheit) - 32)

    # Round the result to 2 decimal places and update the label with the Celsius
    lbl_result["text"] = f"{round(celsius, 2)} \N{DEGREE CELSIUS}"

# Create the main Tkinter application window
window = tk.Tk()

# Create the temperature input box, convert button, and initial Celsius result label
ent_temperature = tk.Entry(window)
btn_convert = tk.Button(window, text="Convert", command=fahrenheit_to_celsius)
lbl_result = tk.Label(window, text="℃")

# Arrange the Entry, Button, and label horizontally from left to right
ent_temperature.pack(side=tk.LEFT)
btn_convert.pack(side=tk.LEFT)
lbl_result.pack(side=tk.LEFT)

# Start the Tkinter event loop to keep the window open and responsive
window.mainloop()
