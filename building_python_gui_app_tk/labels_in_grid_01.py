# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# labels_in_grid_01.py
# =============================================================

# Demonstrate placing Label widgets in separate rows
# using the grid() geometry manager

# Import modules
import tkinter as tk

# Create the main application window
window = tk.Tk()

# Set minimum sizes for the grid row and column
window.columnconfigure(0, minsize=250)
window.rowconfigure([0, 1], minsize=100)

# Create a Label and place it in row 0
label1 = tk.Label(text="A")
label1.grid(row=0, column=0)

# Create a Label and place it in row 1
label2 = tk.Label(text="B")
label2.grid(row=1, column=0)

# Start the Tkinter event loop
window.mainloop()

