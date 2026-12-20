from typing import TYPE_CHECKING

import pygame

from Settings import TILE_SIZE

if TYPE_CHECKING:
    from Game import Game


class Tile:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def draw(self, game: "Game"):
        screen_coords = game.get_coordinate_on_screen(self.x, self.y)
        pygame.draw.rect(
            game.screen,
            "red",
            (screen_coords[0], screen_coords[1], TILE_SIZE, TILE_SIZE),
        )
