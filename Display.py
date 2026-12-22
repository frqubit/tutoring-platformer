from typing import TYPE_CHECKING

import pygame

from Settings import TILE_SIZE

if TYPE_CHECKING:
    from Game import Game


_image_cache = {}


def get_image(path: str, wh: tuple[int, int]) -> pygame.Surface:
    if f"{path}{wh[0]}x{wh[1]}" not in _image_cache:
        loaded = pygame.image.load(path).convert_alpha()
        _image_cache[f"{path}{wh[0]}x{wh[1]}"] = pygame.transform.scale(loaded, wh)
    return _image_cache[f"{path}{wh[0]}x{wh[1]}"]


class GameDisplay:
    def __init__(self, game: "Game"):
        self.game = game

    def rect(self, color, xywh, width=0):
        converted = self.game.get_coordinate_on_screen(xywh[0], xywh[1])

        pygame.draw.rect(
            self.game.screen,
            color,
            (converted[0], converted[1], xywh[2] * TILE_SIZE, xywh[3] * TILE_SIZE),
            width=width,
        )

    def circle(self, color, center, radius):
        converted = self.game.get_coordinate_on_screen(*center)

        pygame.draw.circle(self.game.screen, color, converted, radius * TILE_SIZE)

    def image(self, filepath, xywh):
        converted = self.game.get_coordinate_on_screen(xywh[0], xywh[1])

        self.game.screen.blit(
            get_image(filepath, (int(xywh[2] * TILE_SIZE), int(xywh[3] * TILE_SIZE))),
            converted,
        )
