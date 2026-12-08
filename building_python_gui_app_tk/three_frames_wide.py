# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# three_frames_wide.py
# =============================================================

# Demonstrate how side=tk.LEFT places Frame widgets
# horizontally and how fill-tk.Y expands them vertically

# Import modules
import tkinter as tk

# Create the main application window
window = tk.Tk()

# Create a red Frame and place it on the left side
frame1 = tk.Frame(
    master=window,
    width= 200,
    height=100,
    bg="red",
)
frame1.pack(fill=tk.Y, side=tk.LEFT)

# Create a yellow Frame and place it beside the first
frame2 = tk.Frame(
    master=window,
    width= 100,
    bg="yellow",
)
frame2.pack(fill=tk.Y, side=tk.LEFT)

# Create a blue Frame and place it besides the second
frame3 = tk.Frame(
    master=window,
    width=50,
    bg="blue",
)
frame3.pack(fill=tk.Y, side=tk.LEFT)

# Start the Tkinter event loop
window.mainloop()

