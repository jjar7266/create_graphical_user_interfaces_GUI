# =============================================================
# https://realpython.com
# Course: Build Cross-Platform GUI Apps With Kivy
# Instructor: Darren Jones  (1/03/2023)
# Coded by: Jose "Joe" Ruiz (12/2026)
# 01_coding_exercise.py
# =============================================================
# Build a Kivy Button Layout With Events
"""
Complete MainApp so that .build() returns a vertical BoxLayout with one Button
for each color in COLORS, and pressing any button calls .on_press_button(),
which prints which button was pressed.

This exercise uses a minimal stand-in for Kivy, so no window opens

EXAMPLES:

With the four colors in COLORS, the layout should hold these buttons,
from top to bottom:

Button text     Background color	.index
------------------------------------------
Red	            [1, 0, 0, 1]	    1
Green	        [0, 1, 0, 1]	    2
Blue	        [0, 0, 1, 1]	    3
Purple	        [1, 0, 1, 1]	    4
------------------------------------------

Pressing the Blue button prints a message that names its index
and text, such as:

    Text:
        You pressed button #3: Blue

REQUIREMENTS:
    - .build() returns a BoxLayout that stacks its
       buttons vertically.
    -  The layout holds one Button per entry in COLORS, in the
       same order. Each button’s text is the color’s name, and its
       background color is the color’s RGBA list.
    -  The buttons come from COLORS, so the layout changes when
       the dictionary does.
    -  Each button has an .index attribute with its position,
       counting from 1.
    -  Pressing a button calls .on_press_button(), which prints a
       message that includes the pressed button’s .index and text.
    -  Bonus: Whenever a button is pressed, also set the app’s
       .title to show the text of the button that was pressed last.
"""
# Solution

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button

COLORS = {
    "Red": [1, 0, 0, 1],
    "Green": [0, 1, 0, 1],
    "Blue": [0, 0, 1, 1],
    "Purple": [1, 0, 1, 1],
}


class MainApp(App):
    def build(self):
        """Return a vertical layout with one button per color."""
        layout = BoxLayout(orientation="vertical")

        for index, (color_name, rgba) in enumerate(COLORS.items(), start=1):
            btn = Button(
                text=color_name,
                background_color=rgba,
            )
            btn.index = index
            btn.bind(on_press=self.on_press_button)
            layout.add_widget(btn)

        return layout

    def on_press_button(self, instance):
        """Print which button was pressed."""
        print(f"You pressed button #{instance.index}: {instance.text}")
        self.title = instance.text



if __name__ == "__main__":
    MainApp().run()
