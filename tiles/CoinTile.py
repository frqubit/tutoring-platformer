import pygame

from Settings import TILE_SIZE
from Tile import Tile

BASE_COLOR = "#ffff44"
SHINE_COLOR = "#ffffaa"


class CoinTile(Tile):
    def __init__(self, x, y, tiletype):
        super().__init__(x, y, tiletype)
        self.time_alive = 0

    def get_hitbox(self):
        return (self.x + 0.25, self.y - 0.25, 0.5, 0.5)

    def tick(self, dt):
        self.time_alive += dt

    def on_touch(self, game):
        self.destroy()

    def get_color(self):
        if self.time_alive % 1 < 0.75:
            return BASE_COLOR
        else:
            return SHINE_COLOR

    def draw(self, game):
        screen_coords = game.get_coordinate_on_screen(self.x + 0.25, self.y - 0.25)
        pygame.draw.rect(
            game.screen,
            self.get_color(),
            (
                screen_coords[0],
                screen_coords[1],
                TILE_SIZE / 2,
                TILE_SIZE / 2,
            ),
        )
