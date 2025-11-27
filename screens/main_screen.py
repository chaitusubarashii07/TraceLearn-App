import string
from kivy.uix.screenmanager import Screen
from kivy.properties import StringProperty, ListProperty, BooleanProperty
from kivy.clock import Clock
from kivy.app import App
from kivy.core.audio import SoundLoader
from kivy.properties import NumericProperty

LETTERS_NUMBERS = list("ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789")

class MainScreen(Screen):
    score = 0 
    score_text = StringProperty("Score: 0")
    from_letters_menu = BooleanProperty(False)
    from_numbers_menu = BooleanProperty(False)
    current_index = 0
    current_letter = StringProperty(LETTERS_NUMBERS[0])
    feedback_color = ListProperty([0, 0, 0, 0])
    drawn_points = 0
    dynamic_font_size = NumericProperty(700)
    

    def on_current_letter(self, instance, value):
        length = len(value)

        def _apply(_dt):
            tracing_area = self.ids.tracing_canvas
            tracing_area.set_max_distance_for_shape(value)
            tracing_area.clear_canvas()

        Clock.schedule_once(_apply, 0)  # run right after UI update


        if length == 1:
            self.dynamic_font_size = 700
        elif length == 2:
            self.dynamic_font_size = 500
        elif length == 3:
            self.dynamic_font_size = 350
        else:
            self.dynamic_font_size = 280

    def next_letter(self):
        self.ids.tracing_canvas.clear_canvas()
        self.feedback_color = [0, 0, 0, 0]
        self.ids.feedback_overlay.opacity = 0
        self.drawn_points = 0
        if self.current_index + 1 < len(self.letters):
            self.current_index += 1
            self.current_letter = self.letters[self.current_index]
        else:
            App.get_running_app().go_back()

    def evaluate_tracing(self):
        canvas = self.ids.tracing_canvas
        user_points = canvas.user_points
        drawn_count = len(user_points)

        print(f"[TRACE CHECK] Drawn Points: {drawn_count}")

        if canvas.is_scribble():
            print("[TRACE RESULT] Rejected due to scribbling.")
            self.feedback_color = [1, 0, 0, 0.6]
            self.ids.feedback_overlay.opacity = 1
            self.play_sound("naah")
            Clock.schedule_once(lambda dt: self.clear_and_retry(), 1)
            return

        letter = self.current_letter
        very_hard_letters = ['A','f','E','r','F', 'K', 'Q', 'H','T','X','Y','i','j','k','t','u','x','y','I','1','9','d','l']
        hard_letters = ['r','7','q','m','n','v','y','L','P','V','a']
        
        if letter in very_hard_letters:
            expected = 15
        elif letter in hard_letters:
            expected = 50
        else:
            expected = 70

        print(f"[TRACE RESULT] Drawn: {drawn_count}, Expected: {expected}")

        if drawn_count >= expected:
            self.feedback_color = [0, 1, 0, 0.6]
            self.play_sound("yay")
            App.get_running_app().score += 10
            self.score_text = f"Score: {App.get_running_app().score}"
            self.ids.feedback_overlay.opacity = 1
            Clock.schedule_once(lambda dt: self.auto_advance(), 1.0)
        else:
            self.feedback_color = [1, 0, 0, 0.6]
            self.play_sound("naah")
            self.ids.feedback_overlay.opacity = 1
            Clock.schedule_once(lambda dt: self.clear_and_retry(), 1)


    def play_sound(self, sound_name):
        path = f"sounds/{sound_name}.mp3"
        sound = SoundLoader.load(path)
        if sound:
            if "yay" == sound_name:
                sound.volume = 0.4
            else:
                sound.volume = 0.8
            sound.play()

    def clear_and_retry(self, *args):
        self.ids.feedback_overlay.opacity = 0
        self.ids.tracing_canvas.clear_canvas()
        self.drawn_points = 0

    def auto_advance(self):
        self.hide_overlay()
        self.next_letter()

    def hide_overlay(self):
        self.ids.feedback_overlay.opacity = 0

    def load_letters(self):
        self.letters = list("ABCD")
        self._reset_tracing()

    def load_capital_letters(self):
        self.letters = list(string.ascii_uppercase)
        self._reset_tracing()

    def load_small_letters(self):
        self.letters = list(string.ascii_lowercase)
        self._reset_tracing()

    def load_numbers(self):
        self.letters = [str(i) for i in range(10)]
        self._reset_tracing()

    def _reset_tracing(self):
        self.current_index = 0
        self.current_letter = self.letters[self.current_index]
        self.ids.tracing_canvas.clear_canvas()
        self.feedback_color = [0, 0, 0, 0]
        self.ids.feedback_overlay.opacity = 0
        self.drawn_points = 0