from kivy.core.audio import SoundLoader

class SoundMixin:
    def play_click_sound(self):
        sound = SoundLoader.load("sounds/click.mp3")
        if sound:
            sound.play()
