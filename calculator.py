from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.base import EventLoop

Window.clearcolor = (0, 0, 0, 1)  # Black background


# Bind real keyboard keys to calculator buttons
def keyboard_handler(window, key, scancode, codepoint, modifier):
    key_map = {
        '0': '0', '1': '1', '2': '2', '3': '3', '4': '4',
        '5': '5', '6': '6', '7': '7', '8': '8', '9': '9',
        '.': '.', '+': '+', '-': '-', '*': '*', '/': '/',
        'c': 'C', 'C': 'C', '\r': '=', '\n': '='
    }
    app = App.get_running_app()
    if not app or not hasattr(app, 'solution'):
        return
    if codepoint in key_map:
        btn_text = key_map[codepoint]
        if btn_text == '=':
            app.on_solution(None)
        else:
            fake_btn = type('FakeBtn', (), {'text': btn_text})()
            app.on_button_press(fake_btn)
    elif key == 8:  # Backspace
        app.solution.text = app.solution.text[:-1]

EventLoop.window.bind(on_key_down=keyboard_handler)

class Calculator(App):
    def build(self):
        self.history = []

        main_layout = BoxLayout(orientation="vertical", padding=10, spacing=10)

        # Input field
        self.solution = TextInput(
            multiline=False,
            readonly=True,
            halign="right",
            font_size=40,
            background_color=(0, 0, 0, 1),
            foreground_color=(0, 1, 1, 1)  # Aqua
        )
        main_layout.add_widget(self.solution)

        # Top bar with History button
        top_bar = BoxLayout(size_hint=(1, 0.1))
        history_btn = Button(
            text="[b]History[/b]",
            markup=True,
            background_normal='',
            background_color=(0, 0.5, 0.5, 1)
        )
        history_btn.bind(on_press=self.show_history)
        top_bar.add_widget(Label())  # spacer
        top_bar.add_widget(history_btn)
        main_layout.add_widget(top_bar)

        # Button grid
        buttons = [
            ["7", "8", "9", "/"],
            ["4", "5", "6", "*"],
            ["1", "2", "3", "-"],
            ["C", "0", ".", "+"]
        ]
        grid = GridLayout(cols=4, spacing=10, size_hint=(1, 0.7))

        for row in buttons:
            for label in row:
                btn = Button(
                    text=label,
                    font_size=32,
                    background_normal='',
                    background_color=(0, 0.7, 0.7, 1),
                    color=(0, 0, 0, 1),
                )
                btn.bind(on_press=self.on_button_press)
                grid.add_widget(btn)
        main_layout.add_widget(grid)

        # Equal button
        equals = Button(
            text="[b]=[/b]",
            markup=True,
            font_size=32,
            background_normal='',
            background_color=(0, 1, 1, 1),
            size_hint=(1, 0.2),
        )
        equals.bind(on_press=self.on_solution)
        main_layout.add_widget(equals)

        return main_layout

    def on_button_press(self, instance):
        if instance.text == "C":
            self.solution.text = ""
        else:
            self.solution.text += instance.text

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

        for item in reversed(self.history[-20:]):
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
            auto_dismiss=False
        )
        close_btn.bind(on_press=popup.dismiss)
        popup.open()


if __name__ == "__main__":
    Calculator().run()
