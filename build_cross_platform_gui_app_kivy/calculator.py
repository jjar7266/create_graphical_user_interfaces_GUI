# =============================================================
# https://realpython.com
# Course: Build Cross-Platform GUI Apps With Kivy
# Instructor: Darren Jones  (1/03/2023)
# Coded by: Jose "Joe" Ruiz (12/2026)
# calculator.py
# =============================================================
"""
Kivy Calculator App with enhanced operator button visibility.

Enhancements made beyond the original Real Python tutorial:
- Replaced Kivy's default gray button texture (`background_normal=""`) so
  custom RGBA colors render at full brightness.
- Added color-coded button roles: vibrant orange for operators
  (`/`, `*`, `-`, `+`, `=`), soft red for Clear (`C`), and dark slate
  for digits and the decimal point.
- Increased keypad font size (`font_size=32`, `36` for `=`) with `bold=True`
  and added layout `padding` and `spacing` so keys are easier to distinguish.
"""


# Import the base App class that manages the Kivy application lifecycle
from kivy.app import App

# Import BoxLayout to stack rows vertically and buttons horizontally
from kivy.uix.boxlayout import BoxLayout

# Import Button for clickable calculator keys
from kivy.uix.button import Button

# Import TextInput to create the calculator's top display screen
from kivy.uix.textinput import TextInput


# Inherit from Kivy's base App class to define the calculator application
class MainApp(App):
    # build() construts the calculator UI and initializes state variables
    def build(self):
        # Track valid arithmetic operators for input validation and styling
        self.operators = ["/", "*", "+", "-"]

        # Track whether the previous key pressed was an operator
        self.last_was_operator = None

        # Store the label text of the most recently pressed button
        self.last_button = None

        # Define RGBA color palette (0.0 to 1.0) for high-visibility buttons
        operator_color = [1.0, 0.58, 0.0, 1.0]  # Vibrant orange buttons
        clear_color = [0.85, 0.25, 0.25, 1.0]   # Soft red for "C"
        digit_color = [0.22, 0.24, 0.28, 1.0]   # Dark slate for digits # "."

        # Create the root vertical BoxLayout with slight spacing between rows
        main_layout = BoxLayout(orientation="vertical", padding=6, spacing=6)

        # Create a single-line, read-only, right-aligned display screen
        self.solution = TextInput(
            multiline=False,
            readonly=True,
            halign="right",
            font_size=55,
        )

        # Add the display screen as the top widget in the vertical layout
        main_layout.add_widget(self.solution)

        # Define the 4x4 calculator keypad grid as a 2D list of button labels
        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            [".", "0", "C", "+"],
        ]

        # Loop over each row in the 2D keypad list
        for row in buttons:
            # Create a horizontal BoxLayout with spacing between buttons
            h_layout = BoxLayout()

            # Loop over each button label in the current row
            for label in row:
                # Pick a distinct background color based on the button's role
                if label in self.operators:
                    btn_color = operator_color
                elif label == "C":
                    btn_color = clear_color
                else:
                    btn_color = digit_color

                # Create a Button with solid custom color (background_normal="")
                # and larger font_size so symbols are easy to spot
                button = Button(
                    text=label,
                    font_size=32,
                    bold=True,
                    background_normal="",
                    background_color=btn_color,
                    pos_hint={"center_x": 0.5, "center_y": 0.5},
                )

                # Bind every keypad button's press event to on_button_press()
                button.bind(on_press=self.on_button_press)

                # Add the button from left to right inside the current row
                h_layout.add_widget(button)

            # Add the completed horizontal button row into the main vertical layout
            main_layout.add_widget(h_layout)

        # Create the full-width "=" button using the same high-visibility operator color
        equals_button = Button(
            text="=",
            font_size=36,
            bold=True,
            background_normal="",
            background_color=operator_color,
            pos_hint={"center_x": 0.5, "center_y": 0.5}
        )

        # Bind "=" separately to on_solution() so it evaluates the expression
        equals_button.bind(on_press=self.on_solution)

        # Add the "=" button as the bottom row of the vertical layout
        main_layout.add_widget(equals_button)

        # Return the assembled vertical layout as the root widget
        return main_layout

    # Event callback triggered when any digit, operator, ".", or "C" button is pressed
    def on_button_press(self, instance):
        # Grab the current expression string shown on the calculator screen
        current = self.solution.text

        # Grab the label text of the button that was just pressed
        button_text = instance.text

        if button_text == "C":
            # Clear the solution widget when "C" is pressed
            self.solution.text = ""

        else:
            if current and (
                self.last_was_operator and button_text in self.operators
            ):
                # Don't add two operators right after each other
                return
            elif current == "" and button_text in self.operators:
                # Ignore an operator as the very first character on an empty screen
                return
            else:
                # Append the pressed digit, decimal point, or operator to the display
                new_text = current + button_text
                self.solution.text = new_text

        # Update tracking attributes for the next button press check
        self.last_button = button_text
        self.last_was_operator = self.last_button in self.operators

    # Event callback triggered when the "=" button is pressed
    def on_solution(self, instance):
        # Read the current math expression from the display
        text = self.solution.text

        # Only evaluate if the display is not empty
        if text:
            # Evaluate the math string with eval() and convert the numeric result back to str
            solution = str(eval(self.solution.text))

            # Replace the expression on screen with the computed result
            self.solution.text = solution


# Only launch the application when this script is executed directly
if __name__ == "__main__":
    # Create an instance of the calculator application
    app = MainApp()

    # Start Kivy's main event loop
    app.run()
