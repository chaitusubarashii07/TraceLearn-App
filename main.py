import os
from kivy.app import App
from kivy.uix.screenmanager import Screen, ScreenManager, SlideTransition
from kivy.lang import Builder
from kivy.core.window import Window
from kivy.uix.label import Label
from kivy.properties import NumericProperty
from kivy.clock import Clock
from kivy.animation import Animation


# uncomment while testing on desktop
# Window.size = (360, 640)

# Importing custom screens
from screens.menu_screen import MenuScreen
from screens.letters_menu_screen import LettersMenuScreen
from screens.main_screen import MainScreen
from screens.tracing_area import TracingArea
from screens.numbers_menu_screen import NumbersMenuScreen


kv_path = os.path.join(os.path.dirname(__file__), "kivy_files")

Builder.load_file(os.path.join(kv_path, "backbar.kv"))
Builder.load_file(os.path.join(kv_path, "main_screen.kv"))
Builder.load_file(os.path.join(kv_path, "menu_screen.kv"))
Builder.load_file(os.path.join(kv_path, "letters_menu_screen.kv"))
Builder.load_file(os.path.join(kv_path, "numbers_menu_screen.kv"))

class MyScreenManager(ScreenManager):
    """Custom ScreenManager with a default sliding transition"""
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.transition = SlideTransition(duration=0.5)


class TraceLearnApp(App):
    """Main application class"""
    score = NumericProperty(0)
    def build(self):
        self.screen_manager = MyScreenManager()
        self.screen_manager.add_widget(MenuScreen(name="menu"))
        self.screen_manager.add_widget(LettersMenuScreen(name="letters"))
        self.screen_manager.add_widget(MainScreen(name="main"))
        self.screen_manager.add_widget(NumbersMenuScreen(name="numbers"))

        splash_screen = Screen(name="splash_custom")
        self.screen_manager.add_widget(splash_screen)
        self.screen_manager.current = "splash_custom"

        return self.screen_manager
    
    def set_initial_screen(self, dt):
        self.screen_manager.current = "menu"

    def on_start(self):
        """Handles splash screen animation and navigation"""
        def force_redraw(dt):
            splash_screen = self.screen_manager.get_screen("splash_custom")

            from kivy.core.window import Window
            font_size = Window.width * 0.05

            lbl = Label(
                text="Developed by chaitusubarashii07",
                font_size=font_size,
                color=(1, 1, 1, 0),
                halign="center",
                valign="middle",
                size_hint=(None, None),
                size=(Window.width, Window.height)
            )
            lbl.bind(size=lbl.setter('text_size'))
            splash_screen.add_widget(lbl)

            # Fades in for 1 sec → holds for 1.8 sec → fades out for 1 sec
            fade_in = Animation(color=(1, 1, 1, 1), duration=1)
            hold = Animation(duration=1.8)
            fade_out = Animation(color=(1, 1, 1, 0), duration=1)

            def go_to_menu(*args):
                self.screen_manager.current = "menu"
                self.screen_manager.remove_widget(splash_screen)

            fade_in += hold + fade_out
            fade_out.bind(on_complete=lambda *a: go_to_menu())
            fade_in.start(lbl)

        Clock.schedule_once(force_redraw, 0)

    def refresh_screen(self, dt):
        self.root.current = "menu"


    def go_back(self):
        """Handles back navigation logic"""
        sm = self.root
        current = sm.current
    
        if current == "main":
            main_screen = sm.get_screen("main")
            if main_screen.from_letters_menu:
                sm.current = "letters"
            elif main_screen.from_numbers_menu:
                sm.current = "numbers"
            else:
                sm.current = "menu"
        elif current in ["capital_letters", "small_letters"]:
            sm.current = "letters"
        elif current == "numbers":
            sm.current = "menu"
        elif current == "letters":
            sm.current = "menu"


if __name__ == '__main__':
    TraceLearnApp().run()
