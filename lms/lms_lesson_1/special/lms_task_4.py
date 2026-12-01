import arcade

from pyglet.graphics import Batch

DEFAULT_FONT_SIZE = 40
SCREEN_TITLE = "Rosetta Stone"


class MyGame(arcade.Window):
    def __init__(self, width, height, title, lines, colors, font_size):
        super().__init__(width, height, title)
        self.batch = Batch()

        arcade.set_background_color(arcade.color.WHITE)

        self.lines = lines
        self.colors = colors
        self.font_size = font_size

        self.t1 = arcade.Text(
            text=self.lines[0],
            x=300,
            y=100,
            color=self.colors[0],
            font_size=self.font_size,
            font_name='Arial',
            batch=self.batch,
            anchor_x='center',
            anchor_y='center'
        )
        self.t2 = arcade.Text(
            text=self.lines[1],
            x=300,
            y=200,
            color=self.colors[1],
            font_size=self.font_size,
            font_name='Arial',
            batch=self.batch,
            anchor_x='center',
            anchor_y='center'
        )
        self.t3 = arcade.Text(
            text=self.lines[2],
            x=300,
            y=300,
            color=self.colors[2],
            font_size=self.font_size,
            font_name='Arial',
            batch=self.batch,
            anchor_x='center',
            anchor_y='center'
        )

    def on_draw(self):
        self.clear()

        self.batch.draw()


def setup_game(width=600, height=400, title="Rosetta", lines=None, colors=None, font_size=40):
    lines = lines or ["Ροζέτα Στόουν", "Rosetta stone", "حجر رشيد"]
    colors = colors or [[255, 3, 62], [153, 102, 204], [164, 198, 57]]

    game = MyGame(width, height, title, lines, colors, font_size)
    return game


def main():
    setup_game(
        600, 400, SCREEN_TITLE, ["Ροζέτα Στόουν", "Rosetta stone", "حجر رشيد"],
        [[255, 3, 62], [153, 102, 204], [164, 198, 57]], DEFAULT_FONT_SIZE
    )
    arcade.run()


if __name__ == "__main__":
    main()