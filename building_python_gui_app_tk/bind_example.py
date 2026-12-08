# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# bind_example.py
# =============================================================

# Demonstrate event binding using keyboard and mouse events

# Import modules
import tkinter as tk

# Create the main application window
window = tk.Tk()

# Handle key press events
def handle_keypress(event):
    """Print the character associated to the key pressed"""
    print(event.char)

# Handle left mouse button click events
def handle_click(event):
    """Print a message when the mouse is clicked."""
    print("The button was clicked!")

# Create a Button widget
button = tk.Button(text="Click me!")
button.pack()

# Bind keyboard and mouse events to callback functions
window.bind("<Key>", handle_keypress)
window.bind("<Button-1>", handle_click)

# Start the Tkinter event loop
window.mainloop()




