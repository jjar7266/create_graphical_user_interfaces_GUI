# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# three_frames_responsive.py
# =============================================================

# Demonstrates how fill=tk.BOTH and expand=True allow
# Frame widgets to grow and shrink with the window size


# Import modules
import tkinter as tk

# Create the main application window
window = tk.Tk()

# Create a red Frame that expands in both directions
frame1 = tk.Frame(
    master=window,
    width= 200,
    height=100,
    bg="red",
)
frame1.pack(fill=tk.BOTH, side=tk.LEFT, expand=True)

# Create a yellow Frame that expands with the window
frame2 = tk.Frame(
    master=window,
    width= 100,
    bg="yellow",
)
frame2.pack(fill=tk.BOTH, side=tk.LEFT, expand=True)

# Create a blue Frame that expands with the window
frame3 = tk.Frame(
    master=window,
    width=50,
    bg="blue",
)
frame3.pack(fill=tk.BOTH, side=tk.LEFT, expand=True)

# Start the Tkinter event loop
window.mainloop()

