import arcade
from ui.main_menu import MainMenu


class MainWindow(arcade.Window):
    def __init__(self, width, height, title):
        super().__init__(width, height, title, resizable=False)

        self.background_color = arcade.color.TEA_GREEN

        self.views = {
            "main_menu": MainMenu(),
            "level_select": arcade.View()  # nothing
        }

    def show_named_view(self, view: str):
        if self.views.get(view) is not None:
            self.show_view(self.views.get(view, arcade.View()))

    def setup(self):
        """Game initialization"""
        self.show_named_view("main_menu")

    def on_close(self):
        """Cleaning up"""
        ...

        super().on_close()


def main():
    game = MainWindow(800, 600, "Magnetic Mind")
    game.setup()

    arcade.run()


if __name__ == "__main__":
    main()