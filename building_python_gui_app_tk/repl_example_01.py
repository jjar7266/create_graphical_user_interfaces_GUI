# =================================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (11/2026)
# repl_example_01.py
# ==================================================================
# Create a custom Frame container and position a Label inside it with .place()

# Import modules
import tkinter as tk

window = tk.Tk()
frame = tk.Frame(master=window, width=200, height=100, bg="#18354C")
frame.pack()
label = tk.Label(master=frame, text="Hello, World!")
label.place(x=50, y=30)
window.mainloop()
