# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# three_frames_width.py
# =============================================================
# Demonstrates how fill=tk.X allows Frame widgets to expand
# horizontally and fill the width of the window


# Import modules
import tkinter as tk

# Create the main application window
window = tk.Tk()

# Create a red Frame and stretch it across the window width
frame1 = tk.Frame(
    master=window,
    height=200,
    bg="red",
)
frame1.pack(fill=tk.X)

# Create a yellow Frame and stretch it across the window width
frame2 = tk.Frame(
    master=window,
    height=100,
    bg="yellow",
)
frame2.pack(fill=tk.X)

# Create a blue Frame and stretch it across the window width
frame3 = tk.Frame(
    master=window,
    height=50,
    bg="blue",
)
frame3.pack(fill=tk.X)

# Start the Tkinter event loop
window.mainloop()

