# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# grid_pack_pad_geometry_manager.py
# =============================================================

# Demonstrate the difference between grid padding and
# widget padding using a 3x3 grid of Frames and Labels


# Import modules
import tkinter as tk

# Create the main application window
window = tk.Tk()

# Create a 3x3 grid of Frames with padding between cells
for i in range(3):
    for j in range(3):

        frame = tk.Frame(
            master=window,
            relief=tk.RAISED,
            borderwidth=1
        )

        # Place the Frame in the grid with external padding
        frame.grid(
            row=i,
            column=j,
            padx=5,
            pady=5
        )

        # Create a Label showing the grid coordinates
        label = tk.Label(
            master=frame,
            text=f"Row {i}\nColumn {j}",
        )

        # Add internal padding around the Label
        label.pack(
            padx=5,
            pady=5,
        )

# Start the Tkinter event loop
window.mainloop()

