from Settings import TILE_SIZE
from Tile import Tile


class ImageTile(Tile):
    def __init__(self, x, y, tiletype):
        super().__init__(x, y, tiletype)

    def draw(self, game):
        game.display.image(self.tiletype["image"], self.get_hitbox())
