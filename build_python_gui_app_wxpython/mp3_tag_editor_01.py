# -----------------------------------------------------------------------------
# File: mp3_tag_editor_01.py
# Project: How to Build a Python GUI Application With wxPython
# Author: Jose "Joe" Ruiz
# Tutorial Credit: Mike Driscoll (Real Python)
# Date: December 23, 2026
# -----------------------------------------------------------------------------

"""
MP3 Tag Editor desktop application built with wxPython and eyeD3.
"""

# Import eyeD3 for reading and updating MP3 ID3 metadata tags
import eyed3

# Import glob for matching MP3 files inside a selected folder
import glob

# Import the wxPython GUI toolkit
import wx


class Mp3Panel(wx.Panel):
    """
    Main panel displaying MP3 tags in a ListCtrl and an Edit button.
    """

    def __init__(self, parent):
        """
        Initialize the panel layout, ListCtrl columns, and Edit button.
        """
        # Initialize the wx.Panel parent class
        super().__init__(parent)

        # Create a vertical BoxSizer to stack the list control above the Edit button
        main_sizer = wx.BoxSizer(wx.VERTICAL)

        # Dictionary mapping list row indices to loaded eyeD3 AudioFile objects
        self.row_obj_dict = []

        # Create a report-style ListCtrl with a sunken border for tabular MP3 metadata
        self.list_ctrl = wx.ListCtrl(
            self,
            size=(-1, 100),
            style=wx.LC_REPORT | wx.BORDER_SUNKEN,
        )

        # Add labeled columns for Artist, Album, and Title
        self.list_ctrl.InsertColumn(0, "Artist", width=140)
        self.list_ctrl.InsertColumn(1, "Album", width=140)
        self.list_ctrl.InsertColumn(2, "Title", width=200)
        main_sizer.Add(self.list_ctrl, 0, wx.ALL | wx.EXPAND, 5)

        # Create the Edit button, bind its click event, and center it below the list
        edit_button = wx.Button(self, label="Edit")
        edit_button.Bind(wx.EVT_BUTTON, self.on_edit)
        main_sizer.Add(edit_button, 0, wx.ALL | wx.CENTER, 5)

        # Attach the sizer to the panel
        self.SetSizer(main_sizer)

    def on_edit(self, event):
        """
        Handle clicking the Edit button (placeholder until EditDialog is added)
        """
        print("in on_edit")

    def update_mp3_listing(self, folder_path):
        """
        Populate the ListCtrl with MP3 metadata from the chosen folder.
        """
        print(folder_path)


class Mp3Frame(wx.Frame):
    """
    Top-level main window hosting the Mp3Panel.
    """

    def __init__(self):
        """
        Initialize the main application frame and attach Mp3Panel.
        """
        # Call the wx.Frame parent initializer with the window title
        super().__init__(parent=None, title="Mp3 Tag Editor")

        # Attach the Mp3Panel as the sole child so it fills the frame
        self.panel = Mp3Panel(self)

        # Display the main window
        self.Show()


if __name__ == "__main__":
    # Initialize wx.App (False keeps stdout/stderr in the terminal rather than a popup)
    app = wx.App(False)

    # Instaniate and show the main application frame
    frame = Mp3Frame()

    # Start the main event loop
    app.MainLoop()
