import math

import pygame

from Physics import move_rect_out_of_rect
from Player import Player
from Settings import SCREEN_HEIGHT, TILE_SIZE
from Tile import Tile

game_screen = None


class Game:
    def __init__(self, screen: pygame.surface.Surface):
        global game_screen

        self.player = Player()
        self.screen = screen

        game_screen = self.screen

        self.prev_playerpos = None

        self.tiles = []

        with open("level/level1.txt", "r") as f:
            leveldata = f.read().split("\n")[::-1]
            x = 0
            y = 0
            for line in leveldata:
                for letter in line:
                    if letter == "#":
                        self.tiles.append(Tile(x, y))
                    x += 1
                y += 1
                x = 0

    def get_coordinate_on_screen(self, x, y):
        return [x * TILE_SIZE, SCREEN_HEIGHT - TILE_SIZE * (y + 1)]

    def get_coordinate_from_screen(self, screen_coord):
        return [
            screen_coord[0] / TILE_SIZE,
            -(screen_coord[1] - SCREEN_HEIGHT) / TILE_SIZE - 1,
        ]

    def draw(self):
        self.player.draw(self)

        for tile in self.tiles:
            tile.draw(self)

    def handle_physics(self, dt):
        self.player.handle_physics(self, dt)

        self.prev_playerpos = (self.player.x, self.player.y)

    def check_player_collision(self):
        if self.prev_playerpos is None:
            # no previous point to compare to
            return False

        prev_player_pos = self.get_coordinate_on_screen(
            self.prev_playerpos[0], self.prev_playerpos[1]
        )

        player_pos = self.get_coordinate_on_screen(self.player.x, self.player.y)

        if prev_player_pos == player_pos:
            return False

        any_collides = False

        # Check all of the tiles for a collision
        for tile in self.tiles:
            tile_pos = self.get_coordinate_on_screen(tile.x, tile.y)
            if (
                player_pos[0] > tile_pos[0] - TILE_SIZE
                and player_pos[0] < tile_pos[0] + TILE_SIZE
                and player_pos[1] > tile_pos[1] - TILE_SIZE
                and player_pos[1] < tile_pos[1] + TILE_SIZE
            ):
                any_collides = True
                # move the player out
                new_playerrect = move_rect_out_of_rect(
                    (prev_player_pos[0], prev_player_pos[1], TILE_SIZE, TILE_SIZE),
                    (player_pos[0], player_pos[1], TILE_SIZE, TILE_SIZE),
                    (tile_pos[0], tile_pos[1], TILE_SIZE, TILE_SIZE),
                )
                player_pos = (new_playerrect[0], new_playerrect[1])

        new_playerpos = self.get_coordinate_from_screen(player_pos)
        self.player.x = new_playerpos[0]
        self.player.y = new_playerpos[1]

        self.prev_playerpos = new_playerpos

        return any_collides

    def handle_event(self, event: pygame.event.Event):
        if (
            event.type == pygame.KEYDOWN
            and event.key == pygame.K_SPACE
            and self.player.yspeed == 0
        ):
            self.player.jump()
