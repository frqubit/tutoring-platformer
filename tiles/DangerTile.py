from Settings import TILE_SIZE
from Tile import Tile


class DangerTile(Tile):
    def __init__(self, x, y, tiletype):
        super().__init__(x, y, tiletype)

    def get_hitbox(self):
        return (self.x, self.y - 5 / TILE_SIZE, 1, 1 - 5 / TILE_SIZE)

    def draw(self, game):
        game.display.rect(self.tiletype["color"], self.get_hitbox())
