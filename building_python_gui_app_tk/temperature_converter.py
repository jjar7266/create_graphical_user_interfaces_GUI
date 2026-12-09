# =============================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# temperature_converter.py
# =============================================================
# Building a Temperature Converter

# Import modules
import tkinter as tk


# Define the conversion function triggered by the convert button
def fahrenheit_to_celsius():
    """
    Convert the value for Fahrenheit to Celsius and insert the
    result into lbl_result.
    """

    fahrenheit = ent_temperature.get()
    celsius = (5 / 9) * (float(fahrenheit) - 32)
    lbl_result["text"] = f"{round(celsius, 2)} \N{DEGREE CELSIUS}"


# Create the main window, set the title, and lock its dimensions
window = tk.Tk()
window.title("Temperature Converter")
window.resizable(width=False, height=False)

# Build the input frame containing the temperature Entry and Fahrenheit Label
frm_entry = tk.Frame(master=window)
ent_temperature = tk.Entry(master=frm_entry, width=10)
lbl_temp = tk.Label(master=frm_entry, text="\N{DEGREE FAHRENHEIT}")

# Arrange the Entry and Fahrenheit symbol side by side inside frm_entry
ent_temperature.grid(row=0, column=0, sticky="e")
lbl_temp.grid(row=0, column=1, sticky="w")

# Create the conversion arrow Button and the output result Label
btn_convert = tk.Button(
    master=window,
    text="\N{RIGHTWARDS BLACK ARROW}",
    command=fahrenheit_to_celsius
)
lbl_result = tk.Label(master=window, text="\N{DEGREE CELSIUS}")

# Place the input frame, convert button, and result label across one row
frm_entry.grid(row=0, column=0, padx=10)
btn_convert.grid(row=0, column=1, pady=10)
lbl_result.grid(row=0, column=2, padx=10)

# Start the Tkinter event loop to keep the application running
window.mainloop()

