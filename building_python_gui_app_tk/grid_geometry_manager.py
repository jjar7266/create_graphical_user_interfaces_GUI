# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# grid_geometry_manager.py
# =============================================================

# Demonstrate the grid() geometry manager by arranging
# Frame widgets in a 3x3 row and column layout

# Import modules
import tkinter as tk

# Create the main application window
window = tk.Tk()

# Create a 3x3 grid of Frames and Labels
for i in range(3):
    for j in range(3):

        # Create a raised Frame for the current grid position
        frame = tk.Frame(
            master=window,
            relief=tk.RAISED,
            borderwidth=1
        )

        # Place the Frame at the specified row and column
        frame.grid(
            row=i,
            column=j,
        )

        # Display the row and column coordinates
        label = tk.Label(
            master=frame,
            text=f"Row {i}\nColumn {j}",
        )

        label.pack()

# Start the Tkinter event loop
window.mainloop()

