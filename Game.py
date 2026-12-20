import pygame

from Player import Player
from Settings import SCREEN_HEIGHT, TILE_SIZE
from Tile import Tile


class Game:
    def __init__(self, screen: pygame.surface.Surface):
        self.player = Player()
        self.screen = screen

        self.tiles = [Tile(x, 0) for x in range(15)]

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
        self.player.handle_physics(dt)

        player_pos = self.get_coordinate_on_screen(self.player.x, self.player.y)

        # Check all of the tiles for a collision
        for tile in self.tiles:
            tile_pos = self.get_coordinate_on_screen(tile.x, tile.y)
            if (
                player_pos[0] > tile_pos[0] - TILE_SIZE
                and player_pos[0] < tile_pos[0] + TILE_SIZE
                and player_pos[1] > tile_pos[1] - TILE_SIZE
                and player_pos[1] < tile_pos[1] + TILE_SIZE
            ):
                # move the player out
                self.player.y -= self.player.yspeed
                self.player.yspeed = 0
                player_pos = self.get_coordinate_on_screen(self.player.x, self.player.y)
        new_playerpos = self.get_coordinate_from_screen(player_pos)
        self.player.x = new_playerpos[0]
        self.player.y = new_playerpos[1]

    def handle_event(self, event: pygame.event.Event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            self.player.jump()
