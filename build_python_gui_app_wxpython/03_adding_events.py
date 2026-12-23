# -----------------------------------------------------------------------------
# File: 03_adding_events.py
# Project: How to Build a Python GUI Application With wxPython
# Author: Jose "Joe" Ruiz
# Tutorial Credit: Mike Driscoll (Real Python)
# Date: December 23, 2026
# -----------------------------------------------------------------------------

"""Building on 02_widgets_and_sizer.py by binding wx.EVT_BUTTON to an event handler."""

# Import the wxPython GUI toolkit
import wx


class MyFrame(wx.Frame):
    """
    Top-level application window handling button click events.
    """

    def __init__(self):
        """
        Initialize the main frame, widgets, box sizer, and button event binding.
        """
        # Call the wx.Frame parent initializer with a comfortable starting size
        super().__init__(parent=None, title="Hello World", size=(400, 150))

        # Add a wx.Panel for native Windows background styling and Tab traversal
        panel = wx.Panel(self)

        # Create a vertical BoxSizer to stack child widgets top-to-bottom
        my_sizer = wx.BoxSizer(wx.VERTICAL)

        # Create a single-line text input on the panel and stretch it horizontally
        self.text_ctrl = wx.TextCtrl(panel)
        my_sizer.Add(self.text_ctrl, 0, wx.ALL | wx.EXPAND, 5)

        # Create a push button and bind its click event to self.on_press
        my_btn = wx.Button(panel, label="Press Me")
        my_btn.Bind(wx.EVT_BUTTON, self.on_press)
        my_sizer.Add(my_btn, wx.ALL | wx.CENTER, 5)

        # Attach the sizer to the panel so wxPython manages widget geometry
        panel.SetSizer(my_sizer)

        # Make the window visible on screen
        self.Show()

    def on_press(self, event):
        """
        Read text from self.text_ctrl and print it to the terminal when clicked.
        """
        # Retrieve the current string inside the text control
        value = self.text_ctrl.GetValue()

        # Check whether the input box is empty or contains user text
        if not value:
            print("You didn't enter anything!")
        else:
            print(f'You typed: "{value}"')


if __name__ == "__main__":
    # Initialize the wx.App object before creating any GUI widgets
    app = wx.App()

    # Instantiate the main application frame
    frame = MyFrame()

    # Start the main event loop to process user interactions
    app.MainLoop()
    

