import time
from typing import TYPE_CHECKING

import pygame

from Settings import TILE_SIZE

if TYPE_CHECKING:
    from Game import Game


class Player:
    def __init__(self):
        self.x = 0
        self.y = 5
        self.yspeed = 0
        self.xspeed = 0

    def draw(self, game: "Game"):
        screen_coords = game.get_coordinate_on_screen(self.x, self.y)
        pygame.draw.rect(
            game.screen,
            "black",
            (screen_coords[0], screen_coords[1], TILE_SIZE, TILE_SIZE),
        )

    def handle_physics(self, game: "Game", dt):
        self.yspeed -= 0.01
        self.y += self.yspeed

        # check for gravity first
        if game.check_player_collision():
            print(f"yspeed change made me in the block [{time.process_time()}]")
            self.yspeed = 0

        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.xspeed = -5 * dt
        if keys[pygame.K_d]:
            self.xspeed = 5 * dt
        if not keys[pygame.K_a] and not keys[pygame.K_d]:
            self.xspeed = 0
        self.x += self.xspeed

        if game.check_player_collision():
            self.xspeed = 0

    def jump(self):
        self.yspeed = 0.2
