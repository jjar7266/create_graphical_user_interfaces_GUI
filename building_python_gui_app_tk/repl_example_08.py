# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# repl_example_08.py
# =============================================================

# Insert, read, and delete multiline user input in a Text widget using Button callbacks
import tkinter as tk


def insert_sample_text():
    text_box.insert("1.0", "Hello")
    text_box.insert("2.0", "\nWorld")


def get_text():
    first_char = text_box.get("1.0")
    first_line = text_box.get("1.0", "1.5")
    all_text = text_box.get("1.0", tk.END)
    print(f"First char: {repr(first_char)}")
    print(f"First 5 chars: {repr(first_line)}")
    print(f"All text: {repr(all_text)}")


def clear_text():
    text_box.delete("1.0", tk.END)


window = tk.Tk()

label = tk.Label(text="Multiline Text Box")
text_box = tk.Text()
insert_button = tk.Button(text="Insert Sample", command=insert_sample_text)
get_button = tk.Button(text="Get Text", command=get_text)
clear_button = tk.Button(text="Clear Text", command=clear_text)

label.pack()
text_box.pack()
insert_button.pack()
get_button.pack()
clear_button.pack()

window.mainloop()
