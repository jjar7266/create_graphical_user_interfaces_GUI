# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# command_example.py
# =============================================================

# Demonstrate Button command callbacks by creating a
# simple counter application

# Import modules
import tkinter as tk

# Increase the displayed value by one
def increase():
    value = int(lbl_value["text"])
    lbl_value["text"] = f"{value + 1}"

# Decrease the displayed value by one
def decrease():
    value = int(lbl_value["text"])
    lbl_value["text"] = f"{value - 1}"

# Create the main application window
window = tk.Tk()

# Configure the grid layout
window.rowconfigure(
    0,
    minsize=50,
    weight=1,
)

window.columnconfigure(
    [0, 1, 2],
    minsize=50,
    weight=1,
)

# Create a button that decreases the counter value
btn_decrease = tk.Button(
    master=window,
    text="-",
    command=decrease,
)

btn_decrease.grid(
    row=0,
    column=0,
    sticky="nsew",
)

# Create a Label to display the current value
lbl_value = tk.Label(
    master=window,
    text="0",
)

lbl_value.grid(
    row=0,
    column=1,
)

# Create a button that increases the counter value
btn_increase = tk.Button(
    master=window,
    text="+",
    command=increase,
)

btn_increase.grid(
    row=0,
    column=2,
    sticky="nsew",
)

# Start the Tkinter event loop
window.mainloop()
