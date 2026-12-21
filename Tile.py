from typing import TYPE_CHECKING

import pygame

from Settings import COLORS, TILE_SIZE

if TYPE_CHECKING:
    from Game import Game

TILE_TYPES = {"#": "stone", "G": "grass", "B": "block", "S": "stone"}


class Tile:
    def __init__(self, x, y, tiletype):
        self.x = x
        self.y = y
        self.tiletype = tiletype

    def draw(self, game: "Game"):
        screen_coords = game.get_coordinate_on_screen(self.x, self.y)
        pygame.draw.rect(
            game.screen,
            COLORS[TILE_TYPES[self.tiletype]],
            (screen_coords[0], screen_coords[1], TILE_SIZE, TILE_SIZE),
        )
