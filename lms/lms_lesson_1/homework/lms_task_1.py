import arcade

SCREEN_TITLE = "Origami Cat"
PART = 25


class MyGame(arcade.Window):
    def __init__(self, width, height, title, part):
        super().__init__(width, height, title)
        self.part = part
        arcade.set_background_color(arcade.color.BEIGE)

    def on_draw(self):
        self.clear()
        p = self.part

        polygons = [
            [(1 * p, 18 * p), (4 * p, 15 * p), (2 * p, 12 * p)],
            [(9 * p, 18 * p), (8 * p, 12 * p), (6 * p, 15 * p)],
            [(4 * p, 15 * p), (5 * p, 15 * p), (5 * p, 9 * p), (2 * p, 12 * p)],
            [(5 * p, 15 * p), (6 * p, 15 * p), (8 * p, 12 * p), (5 * p, 9 * p)],
            [(3 * p, 11 * p), (5 * p, 9 * p), (5 * p, 3 * p)],
            [(5 * p, 9 * p), (7 * p, 11 * p), (5 * p, 3 * p)],
            [(7 * p, 11 * p), (11 * p, 7 * p), (9 * p, 3 * p), (5 * p, 3 * p)],
            [(11 * p, 7 * p), (11 * p, 3 * p), (8 * p, 1 * p)],
        ]

        for poly in polygons:
            arcade.draw_polygon_outline(poly, arcade.color.COOL_BLACK, 4)


def setup_game(width=300, height=475, title="Origami Cat", part=25):
    game = MyGame(width, height, title, part)
    return game


def main():
    setup_game(PART * 12, PART * 19, SCREEN_TITLE, PART)
    arcade.run()


if __name__ == "__main__":
    main()
