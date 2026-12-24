# -----------------------------------------------------------------------------
# File: mp3_tag_editor_03.py
# Project: How to Build a Python GUI Application With wxPython
# Author: Jose "Joe" Ruiz
# Tutorial Credit: Mike Driscoll (Real Python)
# Date: December 23, 2026
# -----------------------------------------------------------------------------

"""MP3 Tag Editor (Part 3): Complete working MP3 tag viewer and editor."""

# Import Any to provide explicit type hints for dynamic eyeD3 tag attributes
from typing import Any

# Import eyeD3 for reading and updating MP3 ID3 metadata tags
import eyed3

# Import glob for matching MP3 files inside a slected folder
import glob

# Import the wxPython GUI toolkit
import wx

# Suppress non-critical eyeD3 date parsing warnings in the console
eyed3.log.setLevel("ERROR")


class EditDialog(wx.Dialog):
    """
    Modal dialog allowing the user to edit Artist, Album, and Title ID3 tags.
    """

    def __init__(self, mp3):
        """Initialize the tag editor dialog pre-populated with current MP3 metadata."""
        # Build a dynamic window title using the track's current title
        title = f'Editing "{mp3.tag.title or ""}"'
        super().__init__(parent=None, title=title)

        # Store the loaded eyeD3 AudioFile reference
        self.mp3 = mp3

        # Create the top-level vertical BoxSizer for the dialog rows and buttons
        self.main_sizer = wx.BoxSizer(wx.VERTICAL)

        # Create labeled text inputs pre-populated with existing Artist, Album, and Title tags
        self.artist = wx.TextCtrl(self, value=self.mp3.tag.artist or "")
        self.add_widgets("Artist", self.artist)

        self.album = wx.TextCtrl(self, value=self.mp3.tag.album or "")
        self.add_widgets("Album", self.album)

        self.title = wx.TextCtrl(self, value=self.mp3.tag.title or "")
        self.add_widgets("Title", self.title)

        # Annotate the tag object so Pylance resolves getBestDate() without warnings
        tag: Any = self.mp3.tag

        # Extract the current release year string if a date tag exists
        best_date = tag.getBestDate()
        current_year = str(best_date.year) if best_date else ""

        self.year = wx.TextCtrl(self, value=current_year)
        self.add_widgets("Year", self.year)

        # Create a horizontal sizer for the Save and Cancel buttons
        btn_sizer = wx.BoxSizer()
        save_btn = wx.Button(self, label="Save")
        save_btn.Bind(wx.EVT_BUTTON, self.on_save)
        btn_sizer.Add(save_btn, 0, wx.ALL, 5)
        btn_sizer.Add(wx.Button(self, id=wx.ID_CANCEL), 0, wx.ALL, 5)

        # Add the button row centered at the bottom and attach the main sizer
        self.main_sizer.Add(btn_sizer, 0, wx.CENTER)
        self.SetSizer(self.main_sizer)

    def add_widgets(self, label_text, text_ctrl):
        """
        Add a horizontal row pairing a fixed-width StaticText label with a TextCtrl.
        """
        row_sizer = wx.BoxSizer(wx.HORIZONTAL)
        label = wx.StaticText(self, label=label_text, size=(50, -1))
        row_sizer.Add(label, 0, wx.ALL, 5)
        row_sizer.Add(text_ctrl, 1, wx.ALL | wx.EXPAND, 5)
        self.main_sizer.Add(row_sizer, 0, wx.EXPAND)

    def on_save(self, event):
        """
        Write updated tag values back to the MP3 file on disk and close the dialog.
        """
        self.mp3.tag.artist = self.artist.GetValue()
        self.mp3.tag.album = self.album.GetValue()
        self.mp3.tag.title = self.title.GetValue()

        # Save a valid integer year to recording_date if entered
        year_text = self.year.GetValue().strip()
        if year_text.isdigit():
            self.mp3.tag.recording_date = int(year_text)

        self.mp3.tag.save()
        self.Close()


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
        self.row_obj_dict = {}

        # Track the currently opened directory so the list refreshes after editing
        self.current_folder_path = ""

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
        self.list_ctrl.InsertColumn(3, "Year", width=80)
        main_sizer.Add(self.list_ctrl, 0, wx.ALL | wx.EXPAND, 5)

        # Create the Edit button, bind its click event, and center it below the list
        edit_button = wx.Button(self, label="Edit")
        edit_button.Bind(wx.EVT_BUTTON, self.on_edit)
        main_sizer.Add(edit_button, 0, wx.ALL | wx.CENTER, 5)

        # Attach the sizer to the panel
        self.SetSizer(main_sizer)

    def on_edit(self, event):
        """
        Open EditDialog for the currently selected row and refresh the listin.
        """
        selection = self.list_ctrl.GetFocusedItem()
        if selection >= 0:
            mp3 = self.row_obj_dict[selection]
            dlg = EditDialog(mp3)
            dlg.ShowModal()
            self.update_mp3_listing(self.current_folder_path)
            dlg.Destroy()

    def update_mp3_listing(self, folder_path):
        """
        Scan folder_path for MP3 files, load ID3 tags via eyeD3, and populate ListCtrl.
        """
        self.current_folder_path = folder_path
        self.list_ctrl.ClearAll()
        self.row_obj_dict.clear()

        # Re-insert columns after ClearAll() wipes existing headers and rows
        self.list_ctrl.InsertColumn(0, "Artist", width=140)
        self.list_ctrl.InsertColumn(1, "Album", width=140)
        self.list_ctrl.InsertColumn(2, "Title", width=200)
        self.list_ctrl.InsertColumn(3, "Year", width=80)

        # Find all .mp3 files in the selected directory
        mp3s = glob.glob(folder_path + "/*.mp3")
        mp3_objects = []
        index = 0

        for mp3 in mp3s:
            mp3_object = eyed3.load(mp3)
            if mp3_object is None:
                continue
            if mp3_object.tag is None:
                mp3_object.initTag()
            assert mp3_object.tag is not None

            # Annotate the tag object so Pylance resolves getBestDate() without warnings
            tag: Any = mp3_object.tag

            # Extract the release year from eyeD3's best date if available
            best_date = tag.getBestDate()
            year = str(best_date.year) if best_date else ""

            # Insert row index + Artist in col 0, then populate Album and Title columns
            self.list_ctrl.InsertItem(index, mp3_object.tag.artist or "")
            self.list_ctrl.SetItem(index, 1, mp3_object.tag.album or "")
            self.list_ctrl.SetItem(index, 2, mp3_object.tag.title or "")
            self.list_ctrl.SetItem(index, 3, year)

            mp3_objects.append(mp3_object)
            self.row_obj_dict[index] = mp3_object
            index += 1


class Mp3Frame(wx.Frame):
    """
    Top-level main window hosting the Mp3Panel and File menu bar.
    """

    def __init__(self):
        """
        Initialize the main application frame, panel, and menu bar.
        """
        # Call the wx.Frame parent initializer with the window title
        super().__init__(parent=None, title="MP3 Tag Editor")

        # Attach the Mp3Panel as the sole child so it fills the frame
        self.panel = Mp3Panel(self)

        # Build and attach the File menu bar
        self.create_menu()

        # Display the main window
        self.Show()

    def create_menu(self):
        """
        Create the top menu bar with File -> Open Folder.
        """
        # Initialize the menu bar and the File dropdown menu
        menu_bar = wx.MenuBar()
        file_menu = wx.Menu()

        # Append the Open Folder menu item with an automatic ID and help string
        open_folder_menu_item = file_menu.Append(
            wx.ID_ANY,
            "Open Folder",
            "Open a folder with MP3s",
        )

        # Add the File menu (&File sets Alt+F as the keyboard mnemonic)
        menu_bar.Append(file_menu, "&File")

        # Bind the menu selection event specifically to open_folder_menu_item
        self.Bind(
            event=wx.EVT_MENU,
            handler=self.on_open_folder,
            source=open_folder_menu_item,
        )

        # Attach the configured menu bar to the frame
        self.SetMenuBar(menu_bar)

    def on_open_folder(self, event):
        """
        Open a modal directory picker and pass the selected path to Mp3Panel.
        """
        title = "Choose a directory:"
        dlg = wx.DirDialog(self, title, style=wx.DD_DEFAULT_STYLE)

        # Show the dialog modally and update the listing if the user clicked OK
        if dlg.ShowModal() == wx.ID_OK:
            self.panel.update_mp3_listing(dlg.GetPath())

        # Explicitly destroy the dialog to free native OS resources cleanly
        dlg.Destroy()


if __name__ == "__main__":
    # Initialize wx.App (False keeps stdout/stderr in the terminal rather than a popup)
    app = wx.App(False)

    # Instantiate and show the main application frame
    frame = Mp3Frame()

    # Start the main event loop
    app.MainLoop()

