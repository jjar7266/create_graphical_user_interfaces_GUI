# -----------------------------------------------------------------------------
# File: 02_widgets_and_sizer.py
# Project: How to Build a Python GUI Application With wxPython
# Author: Jose "Joe" Ruiz
# Tutorial Credit: Mike Driscoll (Real Python)
# Date: December 23, 2026
# -----------------------------------------------------------------------------

"""
Building on hello_wx.py by adding wx.Panel, wx.TextCtrl, wx.Button, and wx.BoxSizer.
"""

# Import the wxPython GUI toolkit
import wx


class MyFrame(wx.Frame):
    """
    Top-level application window containing a panel, text control, and a button.
    """

    def __init__(self):
        """
        Initialize the main frame, widgets, and vertical box sizer.
        """
        # Call the wx.Frame parent initializer with a comfortable starting size
        super().__init__(parent=None, title="Hello World", size=(400, 150))

        # Add a wx.Panel for native Windows background styling and Tab traveral
        panel = wx.Panel(self)

        # Create a vertical BoxSizer to stack child widgets top-to-bottom
        my_sizer = wx.BoxSizer(wx.VERTICAL)

        # Create a single-line text input on the panel and stretch it horizontally
        self.text_ctrl = wx.TextCtrl(panel)
        my_sizer.Add(self.text_ctrl, 0, wx.ALL | wx.EXPAND, 5)

        # Create a push button on the panel and center it horizontally
        my_btn = wx.Button(panel, label="Press Me")
        my_sizer.Add(my_btn, 0, wx.ALL | wx.CENTER, 5)

        # Attach the sizer to the panel so wxPython manages widget geometry
        panel.SetSizer(my_sizer)

        # Make the window visible on screen
        self.Show()


if __name__ == "__main__":
    # Initialize the wx.App object before creating any GUI widgets
    app = wx.App()

    # Instantiate the main applicaation frame
    frame = MyFrame()

    # Start the main event loop to process user interactions
    app.MainLoop()
    
