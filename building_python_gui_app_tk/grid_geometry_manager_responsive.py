# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# grid_geometry_manager_responsive.py
# =============================================================

# Demonstrate a responsive grid layout using rowconfigure()
# and columnconfigure() to distribute window space


# Import modules
import tkinter as tk

# Create the main application window
window = tk.Tk()

# Configure each row and column to resize with the window
for i in range(3):
    window.columnconfigure(i, weight=1, minsize=75)
    window.rowconfigure(i, weight=1, minsize=50)

    # Create a 3x3 grid of Frames and Labels
    for j in range(3):

        # Create a raised Frame for the current grid position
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

