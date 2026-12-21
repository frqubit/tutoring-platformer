from typing import TYPE_CHECKING

import pygame

from Physics import get_gravitychange_given_dt
from Settings import PLAYER_JUMPFORCE, TILE_SIZE

if TYPE_CHECKING:
    from Game import Game


class Player:
    def __init__(self):
        self.x = 0
        self.y = 5
        self.yspeed = 0
        self.xspeed = 0

        self.xspawn = 0
        self.yspawn = 5

    def respawn(self):
        self.x = self.xspawn
        self.y = self.yspawn

    def draw(self, game: "Game"):
        screen_coords = game.get_coordinate_on_screen(self.x, self.y)
        pygame.draw.rect(
            game.screen,
            "black",
            (screen_coords[0], screen_coords[1], TILE_SIZE, TILE_SIZE),
        )

    def handle_physics(self, game: "Game", dt):
        self.yspeed -= get_gravitychange_given_dt(dt)
        self.y += self.yspeed

        # check for gravity first
        if game.check_player_collision():
            self.yspeed = 0

        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.xspeed = -8 * dt
        if keys[pygame.K_d]:
            self.xspeed = 8 * dt
        if not keys[pygame.K_a] and not keys[pygame.K_d]:
            self.xspeed = 0
        self.x = max(0, self.x + self.xspeed)

        if game.check_player_collision():
            self.xspeed = 0

    def jump(self):
        self.yspeed = PLAYER_JUMPFORCE / 200
