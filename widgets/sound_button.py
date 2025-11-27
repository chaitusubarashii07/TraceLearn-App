from kivy.uix.button import Button
from kivy.properties import ListProperty
from kivy.animation import Animation
from utils.sound_mixin import SoundMixin

class SoundButton(Button, SoundMixin):
    custom_color = ListProperty([0.3, 0.3, 0.3, 1])

    def on_press(self):
        brighter = [min(1, c + 0.6) for c in self.custom_color[:3]] + [1]
        anim = (
            Animation(custom_color=brighter, duration=0.08) +
            Animation(custom_color=self.custom_color, duration=0.1)
        )
        anim.start(self)

    def on_release(self):
        self.play_click_sound()
        super().on_release()

# divide RGBA values by 255 to convert to Kivy's expected range