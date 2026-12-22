from Tile import Tile


class WinTile(Tile):
    def __init__(self, x, y, tiletype):
        super().__init__(x, y, tiletype)

    def get_hitbox(self):
        return (self.x + 0.15, self.y - 0.15, 0.7, 0.7)

    def on_touch(self, game):
        game.win_level()

    def draw(self, game):
        game.display.circle("yellow", (self.x + 0.5, self.y - 0.5), 0.35)
