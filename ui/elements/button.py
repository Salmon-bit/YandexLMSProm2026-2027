import arcade
from arcade.types import AnchorPoint


class Button:
    def __init__(self, text: str, pos: tuple[int, int], color = arcade.color.SKY_BLUE, text_color = arcade.color.WHITE, text_size: int = 20, **kwargs):
        self.text = text
        self.color = color
        self.text_color = text_color
        self.text_size = text_size
        if kwargs.get('width') is not None:
            self.width = kwargs.get('width', 200)
        else:
            self.width = len(self.text) * text_size * 1.33 + 4
        self.height = text_size * 1.33 + 10
        self.pos = {
            'x': pos[0],
            'y': pos[1],
        }

        self.text_obj = arcade.Text(
            self.text,
            self.pos['x'] + self.width / 2,
            self.pos['y'] + self.height / 4,
            self.text_color,
            self.text_size,
            anchor_x='center',
            anchor_y='baseline',
        )

    def update(self, dt: float):
        # Huh, what can button do on update?
        pass

    def draw(self):
        arcade.draw_rect_filled(
            arcade.rect.XYWH(
                self.pos['x'],
                self.pos['y'],
                self.width,
                self.height,
                AnchorPoint.BOTTOM_LEFT
            ),
            self.color
        )
        self.text_obj.draw()

    def check_click(self, mx, my) -> bool:
        return self.pos['x'] <= mx <= self.pos['x'] + self.width and self.pos['y'] <= my <= self.pos['y'] + self.height