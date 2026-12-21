from typing import TYPE_CHECKING

import pygame

from Settings import COLORS, TILE_SIZE, load_tiletypes

if TYPE_CHECKING:
    from Game import Game

TILE_TYPES = load_tiletypes()


class Tile:
    def __init__(self, x, y, tiletype):
        self.x = x
        self.y = y
        self.tiletype = TILE_TYPES.get(tiletype, TILE_TYPES["error"])

    def draw(self, game: "Game"):
        screen_coords = game.get_coordinate_on_screen(self.x, self.y)
        pygame.draw.rect(
            game.screen,
            COLORS.get(self.tiletype["name"], COLORS["error"]),
            (screen_coords[0], screen_coords[1], TILE_SIZE, TILE_SIZE),
        )
