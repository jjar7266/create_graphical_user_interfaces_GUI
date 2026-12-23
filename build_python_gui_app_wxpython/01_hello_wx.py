# -----------------------------------------------------------------------------
# File: 01_hello_wx.py
# Project: How to Build a Python GUI Application With wxPython
# Author: Jose "Joe" Ruiz
# Tutorial Credit: Mike Driscoll (Real Python)
# Date: December 23, 2026
# -----------------------------------------------------------------------------

"""Class-based Hello World skeleton application built with wxPython."""

# Import the wxPython GUI toolkit
import wx


class MyFrame(wx.Frame):
    """Top-level application window subclassing wx.Frame."""

    def __init__(self):
        """Initialize the main frame and display it on screen."""
        # Call the wx.Frame parent initializer with no parent and a window title
        super().__init__(parent=None, title="Hello World")

        # Add a wx.Panel for native Windows background styling and Tab traversal
        panel = wx.Panel(self)

        # Place a text input 5 pixels from the left and 5 pixels from the top
        self.text_ctrl = wx.TextCtrl(panel, pos=(5, 5))

        # Place a push button 5 pixels from the left and 55 pixels from the top
        my_btn = wx.Button(panel, label="Press Me", pos=(5, 55))

        # Make the window visible immediately upon instantiation
        self.Show()


if __name__ == "__main__":
    # Initialize the wx.App object before creating any GUI widgets
    app = wx.App()

    # Instantiate the main application frame
    frame = MyFrame()

    # Start the main event loop to process user interactions
    app.MainLoop()

