import arcade
from ui.elements.button import Button

class MainMenu(arcade.View):
    def __init__(self):
        super().__init__()

        self.play_btn = Button("Play", (20, 320), width=200)
        self.settings_btn = Button("Settings", (20, 280), width=200)
        self.quit_btn = Button("Quit", (20, 240), width=200)

    def on_draw(self):
        """Drawing logic"""
        self.clear()

        # Drawing buttons
        self.play_btn.draw()
        self.settings_btn.draw()
        self.quit_btn.draw()

    def on_update(self, delta_time):
        """Game logic"""
        pass

    def on_mouse_press(self, x: int, y: int, button: int, modifiers: int) -> None:
        """Checks button press"""
        print(x, y)
        if self.play_btn.check_click(x, y):
            print('Play button clicked')
        if self.settings_btn.check_click(x, y):
            print('Settings button clicked')
        if self.quit_btn.check_click(x, y):
            print('Quit button clicked')
            arcade.exit()