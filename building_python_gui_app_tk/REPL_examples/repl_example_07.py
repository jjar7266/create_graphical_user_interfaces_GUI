# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# repl_example_07.py
# =============================================================

# Retrieve user text from an Entry widget using a Button callback
import tkinter as tk

def get_name():
    name = entry.get()
    print(f"Entered name: {name}")

window = tk.Tk()

label = tk.Label(text="Name")
entry = tk.Entry()
button = tk.Button(text="Submit", command=get_name)

label.pack()
entry.pack()
button.pack()

window.mainloop()


