# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# repl_example_09.py
# =============================================================

# Group and organize Label widgets separate Frame containers
import tkinter as tk

# Create the main application window
window = tk.Tk()

# Instantiate two separate Frame containers (assigned to the root window by default)
frame_a = tk.Frame()
frame_b = tk.Frame()

# Create Label widgets and assign each one to its respective Frame using 'master'
label_a = tk.Label(master=frame_a, text="I'm in Frame A")
label_b = tk.Label(master=frame_b, text="I'm in Frame B")

# Pack each Label inside its parent Frame container
label_a.pack()
label_b.pack()

# Pack both Frames into the main window (packing order determines vertical stacking)
frame_a.pack()
frame_b.pack()

# Start the Tkinter event loop to listen for user interaction
window.mainloop()




