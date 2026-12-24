# =============================================================
# https://realpython.com
# Course: Build Cross-Platform GUI Apps With Kivy
# Instructor: Darren Jones  (1/03/2023)
# Coded by: Jose "Joe" Ruiz (12/2026)
# kv_example.py
# =============================================================

# Import the base App class that manages the Kivy application lifecycle
from kivy.app import App

# Import the Button widget class referenced both here and in button.kv
from kivy.uix.button import Button


# Kivy automatically searches for a matching .kv file based on this class name:
# "ButtonApp" -> strips "App" and Lowercases the rest -> loads "button.kv"
class ButtonApp(App):
    # build() returns a bare Button widget whose visual properties and
    # on_press behavior are configured inside button.kv
    def build(self):
        return Button()

    # Callback method triggered from button.kv via "on_press: app.on_press_button()"
    # Notice "instance" isn't required here because button.kv calls this method directly
    def on_press_button(self):
        print("You pressed the button!")


# Only run the application when this script is executed directly
if __name__ == "__main__":
    # Create an instance of ButtonApp (which triggers automatic loading of button.kv)
    app = ButtonApp()

    # Start Kivy's main event loop
    app.run()
