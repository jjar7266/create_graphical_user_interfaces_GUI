# =============================================================
# https://realpython.com
# Course: Build Cross-Platform GUI Apps With Kivy
# Instructor: Darren Jones  (1/03/2023)
# Coded by: Jose "Joe" Ruiz (12/2026)
# display_image.py
# =============================================================

# Import Path to build a reliable file path relative to this script
from pathlib import Path

# Import the base App class that manages the Kivy application lifecycle
from kivy.app import App

# Import the Image widget used to load and display image files on screen
from kivy.uix.image import Image

# Anchor the project directory to this file's location so the image loads
# even if the script is launched from a different working directory
BASE_DIR = Path(__file__).resolve().parent


# Every Kivy app must inherit from Kivy's base App class
class MainApp(App):

    # build() is called automatically when the app starts and sets the root widget
    def build(self):

        # Build the full path to the image file and convert it to a string.
        # because Kivy's Image.source property expects a str path (not a Path object)
        image_path = str(BASE_DIR / "images" / "real_python.png")

        # Create an Image widget pointing to the image file
        # By default, Kivy centers the image and preserves its aspect ratio
        img = Image(source=image_path)

        # Return the Image widget as the root widget of the window
        return img


# Only run the application when this script is executed directly
if __name__ == "__main__":
    # Instantiate our custom Kivy application class
    app = MainApp()

    # Start Kivy's main event loop (opens the window and renders the image)
    app.run()


