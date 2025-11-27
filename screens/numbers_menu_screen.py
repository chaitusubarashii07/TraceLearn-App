from kivy.uix.screenmanager import Screen
from kivy.uix.popup import Popup
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label

class NumbersMenuScreen(Screen):
    def open_custom_number_input(self):
        layout = BoxLayout(orientation='vertical', spacing=10, padding=10)

        start_input = TextInput(hint_text="Start (For Example: 1)", input_filter='int', multiline=False)
        end_input = TextInput(hint_text="End (For Example: 20)", input_filter='int', multiline=False)
        status_label = Label(text="", color=[1, 0, 0, 1]) 

        def on_submit(instance):
            try:
                start = int(start_input.text)
                end = int(end_input.text)
                if start >= end or end > 1000:
                    status_label.text = "Invalid range. Max: 100"
                    return
                main_screen = self.manager.get_screen('main')
                main_screen.letters = [str(i) for i in range(start, end + 1)]
                main_screen._reset_tracing()
                main_screen.from_letters_menu = False
                self.manager.current = "main"
                popup.dismiss()
            except ValueError:
                status_label.text = "Please enter valid numbers"

        submit_button = Button(text="Start Tracing", size_hint_y=None, height=50)
        submit_button.bind(on_press=on_submit)

        layout.add_widget(start_input)
        layout.add_widget(end_input)
        layout.add_widget(status_label)
        layout.add_widget(submit_button)

        popup = Popup(title="Enter Number Range", content=layout, size_hint=(0.8, 0.5))
        popup.open()




