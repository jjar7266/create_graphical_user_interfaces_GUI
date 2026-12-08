# =================================================================
# https://realpython.com
# Course: Building a Python GUI Application with Tkinter
# Instructor: Darren Jones (using Python 3.12)
# Coded by: Jose "Joe" Ruiz (12/2026)
# coding_exercise_03.py
# ==================================================================
# Lay Out a Grid That Resizes
"""
Write a function build_grid() that fills a window with a grid of
cells that grow when the window does.

The .grid() geometry manager splits a window into rows and columns,
and you place a widget by passing row and column indices that both
start at zero. A grid on its own stays hunched in the top left corner
when the window grows, though. To make it stretch, call .rowconfigure()
and .columnconfigure() on the window and give each row and column a weight,
plus a minisize that keeps cells readable when the window shrinks.

EXAMPLES:

Python

    window = tk.Tk()
    build_grid(window, 2, 3)
    window.mainloop()

The window fills with two rows of three cells, each one
stretching as the window is resized.

REQUIREMENTS:
    - build_grid() should take a window, a number of rows, and
      a number of columns
    - Each cell should be a Frame
    - Each frame should sit at its own row and column of the grid
    - Every row and column should grow with the window, and should
      never shrink below 50 pixels
    - Bonus: have the frames fill their cells in every direction
      instead of sitting in the middle
"""
# Solution

import tkinter as tk


def build_grid(window, rows, columns):
    """Fill window with a grid of cells that grow with it."""

    # Configure each row to resize with the window
    for row in range(rows):
        window.rowconfigure(
            row,
            weight=1,
            minsize=50,
        )

    # Configure each column to resize with the window
    for col in range(columns):
        window.columnconfigure(
            col,
            weight=1,
            minsize=50,
        )

    # Create a Frame for every row and column position
    for row in range(rows):
        for col in range(columns):

            # Create a cell Frame
            frame = tk.Frame(window)

            # Place the Frame in the grid and allow it to fill
            # the entire grid cell
            frame.grid(
                row=row,
                column=col,
                sticky="nsew",
                padx=5,
                pady=5,
            )


# Run the exercise example
if __name__ == "__main__":
    window = tk.Tk()

    build_grid(window, 2, 3)
    
    window.mainloop()
