# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# three_frames.py
# =============================================================
# Demonstrates how multiple Frame widgets stack vertically
# when packed into the same parent window


# Import modules
import tkinter as tk

# Create the main application window
window = tk.Tk()

# Create a large red Frame and pack it into the window
frame1 = tk.Frame(
    master=window,
    width=200,
    height=200,
    bg="red",
)
frame1.pack()

# Create a medium yellow Frame and pack it below the first
frame2 = tk.Frame(
    master=window,
    width=100,
    height=100,
    bg="yellow",
)
frame2.pack()

# Create a small blue Frame and pack it below the second
frame3 = tk.Frame(
    master=window,
    width=50,
    height=50,
    bg="blue",
)
frame3.pack()

# Start the Tkinter event loop
window.mainloop()

