from typing import TYPE_CHECKING

from Settings import load_tiletypes

if TYPE_CHECKING:
    from Game import Game

TILE_TYPES = load_tiletypes()


class Tile:
    def __init__(self, x, y, tiletype):
        self.x = x
        self.y = y
        self.tiletype = TILE_TYPES.get(tiletype, TILE_TYPES["error"])
        self.destroymark = False

    def destroy(self):
        self.destroymark = True

    def get_hitbox(self) -> tuple[float, float, float, float]:
        return (self.x, self.y, 1, 1)

    def draw(self, game: "Game"):
        game.display.rect(self.tiletype["color"], self.get_hitbox())

    def tick(self, dt):
        pass

    def on_touch(self, game: "Game"):
        pass
