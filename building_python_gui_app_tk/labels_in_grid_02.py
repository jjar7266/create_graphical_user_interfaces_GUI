# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# labels_in_grid_02.py
# =============================================================

# Demonstrate how the sticky option controls widget
# alignment within a grid cell


# Import modules
import tkinter as tk

# Create the main application window
window = tk.Tk()

# Set minimum sizes for the grid row and column
window.columnconfigure(0, minsize=250)
window.rowconfigure([0, 1], minsize=100)

# Create a Label and align it to the top of the first cell
label1 = tk.Label(text="A")
label1.grid(row=0, column=0, sticky="n")

# Create a Label and align it to the top of the second cell
label2 = tk.Label(text="B")
label2.grid(row=1, column=0, sticky="n")

# Start the Tkinter event loop
window.mainloop()

