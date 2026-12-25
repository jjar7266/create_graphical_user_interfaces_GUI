# =============================================================
# https://realpython.com
# Course: Build Cross-Platform GUI Apps With Kivy
# Instructor: Darren Jones  (1/03/2023)
# Coded by: Jose "Joe" Ruiz (12/2026)
# 02_coding_exercise.py
# =============================================================
# Wire Up a Kivy Door Keypad
"""
Complete KeypadApp by adding rows of buttons built from KEYS below the provided
display, then write the handlers so that pressing digits enters a code and
pressing Enter checks it against CODE.

This exercise uses a minimal stand-in for Kivy, so no window opens.

EXAMPLES:

Each row shows the buttons pressed on a fresh keypad and the
display text afterward:


Buttons pressed	          Display
2 5	                      25
1 2 C 7	                  7
1 2 3 4 Enter	          Try again (TRY_AGAIN)
2 5 8 0 Enter	          Unlocked (UNLOCKED)

REQUIREMENTS:
    - Below the display, each row of KEYS becomes its own row
      of buttons, in order, with each key as a button’s text.
    - Pressing a digit adds it to the end of the display’s text,
      which is the .text attribute of self.display.
    - Pressing C clears the display.
    - Pressing Enter shows UNLOCKED when the display matches
      CODE and TRY_AGAIN otherwise.
    - BONUS: The display never holds more digits than CODE has.
    - BONUS: After UNLOCKED or TRY_AGAIN shows, the next digit
      replaces the message and starts a new code.
"""
# Solution
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput

CODE = "2580"
UNLOCKED = "Unlocked"
TRY_AGAIN = "Try again"
KEYS = [
    ["1", "2", "3"],
    ["4", "5", "6"],
    ["7", "8", "9"],
    ["C", "0", "Enter"],
]


class KeypadApp(App):
    def build(self):
        """Return the keypad layout."""
        main_layout = BoxLayout(orientation="vertical")
        self.display = TextInput(
            readonly=True,
            halign="center",
            font_size=40,
        )
        main_layout.add_widget(self.display)

        for row in KEYS:
            row_layout = BoxLayout()
            for key in row:
                button = Button(text=key)
                if key == "Enter":
                    button.bind(on_press=self.on_enter)
                else:
                    button.bind(on_press=self.on_key_press)
                row_layout.add_widget(button)
            main_layout.add_widget(row_layout)

        return main_layout

    def on_key_press(self, instance):
        """Add a digit to the display, or clear it on C."""
        key = instance.text

        if key == "C":
            self.display.text = ""
            return

        if self.display.text in (UNLOCKED, TRY_AGAIN):
            self.display.text = ""

        if len(self.display.text) < len(CODE):
            self.display.text += key

    def on_enter(self, instance):
        """Check the code on the display."""
        if self.display.text == CODE:
            self.display.text = UNLOCKED
        else:
            self.display.text = TRY_AGAIN


if __name__ == "__main__":
    KeypadApp().run()
