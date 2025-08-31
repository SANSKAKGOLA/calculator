from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.core.window import Window

# Set color theme
Window.clearcolor = (0, 0, 0, 1)  # Black background

class Calculator(App):
    def build(self):
        self.history = []  # Store calculations

        main_layout = BoxLayout(orientation="vertical", padding=10, spacing=10)

        # Input field
        self.solution = TextInput(
            multiline=False,
            readonly=True,
            halign="right",
            font_size=40,
            background_color=(0, 0, 0, 1),
            foreground_color=(0, 1, 1, 1)  # Aqua text
        )
        main_layout.add_widget(self.solution)

        # Top bar with history button
        top_bar = BoxLayout(size_hint=(1, 0.1))
        history_btn = Button(
            text="History",
            background_normal='',
            background_color=(0, 0.5, 0.5, 1),  # Aqua
            bold=True
        )
        history_btn.bind(on_press=self.show_history)
        top_bar.add_widget(Label())  # Left filler
        top_bar.add_widget(history_btn)
        main_layout.add_widget(top_bar)

        # Buttons grid
        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            [".", "0", "C", "+"]
        ]
        grid = GridLayout(cols=4, spacing=10, size_hint=(1, 0.7))

        for row in buttons:
            for label in row:
                btn = Button(
                    text=label,
                    font_size=32,
                    background_normal='',
                    background_color=(0, 0.7, 0.7, 1),  # Aqua 3D effect
                    color=(0, 0, 0, 1),
                )
                btn.bind(on_press=self.on_button_press)
                grid.add_widget(btn)
        main_layout.add_widget(grid)

        # Equal button
        equals = Button(
            text="=",
            font_size=32,
            background_normal='',
            background_color=(0, 1, 1, 1),  # Bright Aqua
            size_hint=(1, 0.2),
            bold=True
        )
        equals.bind(on_press=self.on_solution)
        main_layout.add_widget(equals)

        return main_layout

    def on_button_press(self, instance):
        text = instance.text
        if text == "C":
            self.solution.text = ""
        else:
            self.solution.text += text

    def on_solution(self, instance):
        try:
            result = str(eval(self.solution.text))
            self.history.append(self.solution.text + " = " + result)
            self.solution.text = result
        except:
            self.solution.text = "Error"

    def show_history(self, instance):
        layout = BoxLayout(orientation="vertical")
        scroll = ScrollView()
        history_layout = BoxLayout(orientation="vertical", size_hint_y=None)
        history_layout.bind(minimum_height=history_layout.setter("height"))

        for item in reversed(self.history[-20:]):  # Show last 20 entries
            lbl = Label(
                text=item,
                font_size=20,
                color=(0, 1, 1, 1),
                size_hint_y=None,
                height=40
            )
            history_layout.add_widget(lbl)

        scroll.add_widget(history_layout)
        layout.add_widget(scroll)

        close_btn = Button(text="Close", size_hint=(1, 0.2))
        layout.add_widget(close_btn)

        popup = Popup(
            title="Calculation History",
            content=layout,
            size_hint=(0.8, 0.8),
            background_color=(0, 0, 0, 1)
        )
        close_btn.bind(on_press=popup.dismiss)
        popup.open()


if __name__ == "_main_":
    Calculator().run()