# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# grid_sticky.py
# =============================================================

# Demonstrate how different sticky values affect widget
# alignment and stretching within grid cells


# Import modules
import tkinter as tk

# Create the main application window
window = tk.Tk()

# Configure the grid row and columns
window.rowconfigure(0, minsize=100)
window.columnconfigure([0, 1, 2, 3], minsize=100)

# Create Labels that will demonstrate sticky behavior
label1 = tk.Label(text="1", bg="black", fg="white")
label2 = tk.Label(text="2", bg="black", fg="white")
label3 = tk.Label(text="3", bg="black", fg="white")
label4 = tk.Label(text="4", bg="black", fg="white")

# Default placement within the grid cell
label1.grid(row=0, column=0)

# Stretch horizontally (east-west)
label2.grid(row=0, column=1, sticky="ew")

# Stretch vertically (north-south)
label3.grid(row=0, column=2, sticky="ns")

# Stretch in all directions and fill the entire cell
label4.grid(row=0, column=3, sticky="nsew")

# Start the Tkinter event loop
window.mainloop()
