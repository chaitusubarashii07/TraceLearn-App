from kivy.uix.screenmanager import Screen
from kivy.clock import Clock
from kivy.core.audio import SoundLoader

class MenuScreen(Screen):
    sound_played = False

    def on_enter(self):
        # Forces a layout update/render shortly after screen loads
        Clock.schedule_once(self.refresh_screen_and_play_sound, 0.3)

    def refresh_screen_and_play_sound(self, dt):
        self.canvas.ask_update()
        self.do_layout() 

        if not self.sound_played:
            sound = SoundLoader.load('sounds/welcome.mp3')
            if sound:
                sound.play()
            self.sound_played = True
