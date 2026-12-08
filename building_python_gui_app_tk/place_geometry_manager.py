# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# place_geometry_manager.py
# =============================================================

# Demonstrate the place() geometry manager by positioning
# Label widgets using specific x and y coordinates

# Import modules
import tkinter as tk

# Create the main application window
window = tk.Tk()

# Create a Frame that will contain the Labels
frame = tk.Frame(
    master=window,
    width=150,
    height=150,
)
frame.pack()

# Create a Label positioned at the top-left corner
label1 = tk.Label(
    master=frame,
    text="I'm at (0,0)",
    bg="red",
)
label1.place(x=0, y=0)

# Create a Label positioned at a specific coordiante
label2 = tk.Label(
    master=frame,
    text="I'm at (55, 75)",
    bg="yellow",
    fg="black",
)
label2.place(x=55, y=75)

# Start the Tkinter event loop
window.mainloop()
