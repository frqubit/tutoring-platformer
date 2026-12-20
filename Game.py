import pygame

from Settings import SCREEN_HEIGHT, SCREEN_WIDTH, TILE_SIZE


class Game:
    def __init__(self):
        self.player_x = 0
        self.player_y = 5
        self.player_yspeed = 0

    def get_coordinate_on_screen(self, x, y):
        return [x * TILE_SIZE, SCREEN_HEIGHT - TILE_SIZE * (y + 1)]

    def draw(self, screen):
        player_coordinate = self.get_coordinate_on_screen(self.player_x, self.player_y)
        pygame.draw.rect(
            screen,
            "black",
            (player_coordinate[0], player_coordinate[1], TILE_SIZE, TILE_SIZE),
        )

        ground_coordinate = self.get_coordinate_on_screen(0, 0)
        pygame.draw.rect(
            screen,
            "red",
            (ground_coordinate[0], ground_coordinate[1], SCREEN_WIDTH, TILE_SIZE),
        )

    def handle_physics(self):
        self.player_y += self.player_yspeed
        self.player_yspeed -= 0.01

        if self.player_y <= 1:
            self.player_y = 1
