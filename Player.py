from typing import TYPE_CHECKING

import pygame

pygame.font.init()

from Physics import get_gravitychange_given_dt
from Settings import PLAYER_JUMPFORCE, PLAYER_MAXHEALTH, TILE_SIZE

if TYPE_CHECKING:
    from Game import Game

HEALTH_FONT = pygame.font.SysFont("Arial", 30)


class Player:
    def __init__(self):
        self.x = 0
        self.y = 5
        self.yspeed = 0
        self.xspeed = 0

        self.xspawn = 0
        self.yspawn = 5

        self.health = PLAYER_MAXHEALTH
        self.time_since_damage = 5  # anything bigger than 1 doesn't do anything

    def respawn(self):
        self.x = self.xspawn
        self.y = self.yspawn
        self.xspeed = 0
        self.yspeed = 0
        self.health = PLAYER_MAXHEALTH
        self.time_since_damage = 5

    def draw(self, game: "Game"):
        screen_coords = game.get_coordinate_on_screen(self.x, self.y)
        pygame.draw.rect(
            game.screen,
            (255 * (1 - min(self.time_since_damage, 0.5) * 2), 0, 0),
            (screen_coords[0], screen_coords[1], TILE_SIZE, TILE_SIZE),
        )

        self.time_since_damage += game.dt

        health_text = HEALTH_FONT.render(
            f"{self.health}/{PLAYER_MAXHEALTH}", True, "red"
        )
        game.screen.blit(health_text, (15, 15))

    def damage(self, amount: int):
        if self.time_since_damage < 0.5:
            # damage cooldown
            return

        self.health -= amount
        self.time_since_damage = 0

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
