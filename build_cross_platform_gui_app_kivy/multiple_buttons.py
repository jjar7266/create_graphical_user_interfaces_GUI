# =============================================================
# https://realpython.com
# Course: Build Cross-Platform GUI Apps With Kivy
# Instructor: Darren Jones  (1/03/2023)
# Coded by: Jose "Joe" Ruiz (12/2026)
# multiple_buttons.py
# =============================================================

# Import Python's built-in random module to pick random button colors
import random

# Import the base App class that manages teh Kivy application lifecycle
from kivy.app import App

# Import the Button widget for clickable interactive buttons
from kivy.uix.button import Button

# Import BoxLayout, which arranges child widgets in a single row or column
from kivy.uix.boxlayout import BoxLayout

# Define RGBA color lists using normalized floats from 0.0 to 1.0:
# [Red, Green, Blue, Alpha (opacity where 1 = fully opaque)]
red    = [1, 0, 0, 1]
green  = [0, 1, 0, 1]
blue   = [0, 0, 1, 1]
purple = [1, 0, 1, 1]

# Group the RGBA colors into a list so random.choice() can pick from them
colors = [red, green, blue, purple]


# Inherit from Kivy's base App class to define the application
class HBoxLayoutExample(App):
    # Build() contructs and returns the root layout for the window
    def build(self):
        # Create a horizontal BoxLayout (orientation defaults to "horizontal")
        # padding=10 add a 10-pixel margin around the inside edges of the layout
        layout = BoxLayout(padding=10)

        # Loop 5 times (i = 0 through 4) to create and add 5 buttons
        for i in range(5):
            # Create a Button with numbered text and a random RGBA tint
            btn = Button(
                text=f"Button #{i+1}",
                background_color=random.choice(colors),
            )

            # Attach a custom attribute (.index) directly onto the Button object
            # so the click handler knows which button number was pressed
            btn.index = i + 1

            # Bind the button's "on_press" event to our callback method
            # Kivy automatically passes the clicked Button object as "instance"
            btn.bind(on_press=self.on_press_button)

            # Add each configured button from left to right inside the BoxLayout
            layout.add_widget(btn)

        # Return the BoxLayout container as the root widget of the app
        return layout

    # Event callback triggered whenever any bound button is pressed
    # "instance" receives the exact Button widget that fired the event
    def on_press_button(self, instance):
        # Read the custom .index attribute we stored on that button earlier
        print(f"You pressed Button #{instance.index}")


# Only launch the application when this script is run directly
if __name__ == "__main__":
    # Create an instance of the application
    app = HBoxLayoutExample()

    # Start Kivy's main event loop (opens the window and listens for clicks)
    app.run()


