import pygame

from Settings import TILE_SIZE
from Tile import Tile


class DangerTile(Tile):
    def __init__(self, x, y, tiletype):
        super().__init__(x, y, tiletype)

    def get_hitbox(self):
        return (self.x, self.y - 5 / TILE_SIZE, 1, 1 - 5 / TILE_SIZE)

    def draw(self, game):
        screen_coords = game.get_coordinate_on_screen(self.x, self.y)
        pygame.draw.rect(
            game.screen,
            self.tiletype["color"],
            (screen_coords[0], screen_coords[1] + 5, TILE_SIZE, TILE_SIZE - 5),
        )
