import arcade
from arcade.types import Color

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Flying squares"


class MyGame(arcade.Window):
    def __init__(self, width, height, title, side, color: str):
        super().__init__(width, height, title)
        self.side = side
        self.width = width
        self.height = height

        self.color = [int(color[h:h+2], 16) for h in range(1, len(color), 2)]
        arcade.set_background_color(arcade.color.BLACK)

    def setup(self):
        self.points = [  # Список списков координат квадратов для рисования
            [
                self.width / 2 - self.side / 2,
                0,
                self.side,
                self.side,
            ],
            [
                self.width / 2 - self.side / 2,
                0,
                self.side,
                self.side
            ]
        ]

    def on_draw(self):
        """Этот метод отвечает за отрисовку содержимого окна"""
        self.clear()

        for s in self.points:
            arcade.draw_lbwh_rectangle_filled(*s, color=self.color)

    def on_update(self, delta_time):
        """Этот метод отвечает за обновление логики игры (анимации, взаимодействия и т. д.)"""
        self.points[1][0] += 2
        self.points[1][1] += 2

        self.points[0][0] -= 2
        self.points[0][1] += 2


def setup_game(width=900, height=600, title="Flying squares", side=100, color="#ff40ff"):
    game = MyGame(width, height, title, side, color)
    game.setup()
    return game


def main():
    setup_game(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    arcade.run()


if __name__ == "__main__":
    main()