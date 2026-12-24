# =============================================================
# https://realpython.com
# Course: Build Cross-Platform GUI Apps With Kivy
# Instructor: Darren Jones  (1/03/2023)
# Coded by: Jose "Joe" Ruiz (12/2026)
# hello_world.py
# =============================================================

# Import the bass App class that manages the Kivy application lifecycle
from kivy.app import App

# Import the Label widget used to display non-editable text on screen
from kivy.uix.label import Label


# Every Kivy app must inherit from Kivy's base App class
class MainApp(App):

    # build() is called automatically by Kivy when the app starts
    # Whatever widget it returns becomes the root widget of the window
    def build(self):

        # Create a Label widget with custom text and scalable pixel font size
        # "sp" (scale-independent pixels) adjusts cleanly across screen DPIs
        label = Label(
            text="Hello from Kivy",
            font_size="40sp",
        )

        # Return the label as the root widget to render inside the window
        return label



# Only run the application if this file is executed directly
if __name__ == "__main__":

    # Instantiate our custom Kivy application class
    app = MainApp()

    # Start Kivy's main event loop (opens the window and listens for events)
    app.run()


