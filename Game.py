import math

import pygame

from Player import Player
from Settings import SCREEN_HEIGHT, TILE_SIZE
from Tile import Tile


# in form of (x, y, w, h) for all three
def move_rect_out_of_rect(prev_rect1, rect1, rect2):
    # Deconstruct rects
    prevx1, prevy1, prevw1, prevh1 = prev_rect1
    x1, y1, w1, h1 = rect1
    x2, y2, w2, h2 = rect2

    if x1 == prevx1 and y1 == prevy1:
        # They didn't move in the first place
        return rect1

    # Get collision box
    inter_x1 = max(x1, x2)
    inter_y1 = max(y1, y2)
    inter_x2 = min(x1 + w1, x2 + w2)
    inter_y2 = min(y1 + h1, y2 + h2)

    if inter_x1 >= inter_x2 or inter_y1 >= inter_y2:
        # no changes required
        return rect1

    # Bounding box corners
    corners = [
        (inter_x1, inter_y1),
        (inter_x2, inter_y1),
        (inter_x2, inter_y2),
        (inter_x1, inter_y2),
    ]

    # Get corner farthest from the original
    c1x = prevx1 + prevw1 / 2
    c1y = prevy1 + prevh1 / 2
    corner_Dsfromrect = [
        (math.sqrt((x - c1x) ** 2 + (y - c1y) ** 2), i)
        for i, (x, y) in enumerate(corners)
    ]
    corner_Dsfromrect.sort()
    farthest_corner = corners[corner_Dsfromrect[-1][1]]

    # get distance moved from prev to current
    dx = x1 - prevx1
    dy = y1 - prevy1

    # get collide points given directional line and rect
    t_enter = float("-inf")
    t_exit = float("inf")

    collide_point1 = None
    collide_point2 = None

    # dx and dy can't both be 0 since we checked if the
    # rects are the same topleft earlier and they aren't
    # at this point of the function

    if dx == 0:
        # vertical line
        collide_point1 = (farthest_corner[0], inter_y1)
        collide_point2 = (farthest_corner[0], inter_y1)
    elif dy == 0:
        collide_point1 = (inter_x1, farthest_corner[1])
        collide_point2 = (inter_x2, farthest_corner[1])
    else:
        tx1 = (x2 - farthest_corner[0]) / dx
        tx2 = (x2 + w2 - farthest_corner[0]) / dx
        t_enter = max(t_enter, min(tx1, tx2))
        t_exit = min(t_exit, max(tx1, tx2))

        ty1 = (y2 - farthest_corner[1]) / dy
        ty2 = (y2 + h2 - farthest_corner[1]) / dy
        t_enter = max(t_enter, min(ty1, ty2))
        t_exit = min(t_exit, max(ty1, ty2))

        if t_enter > t_exit:
            print(
                "warn: collision but no rect collide points, returning colliding rect"
            )
            return rect1

        collide_point1 = (
            farthest_corner[0] + t_enter * dx,
            farthest_corner[1] + t_enter * dy,
        )

        collide_point2 = (
            farthest_corner[0] + t_exit * dx,
            farthest_corner[1] + t_exit * dy,
        )

    # Get distances of two collide points from original position
    collide1_dist = [
        (math.sqrt((x - prevx1) ** 2 + (y - prevy1) ** 2), (x, y))
        for x, y in [collide_point1, collide_point2]
    ]
    collide1_dist.sort()

    closer_collide = collide1_dist[0][1]

    # move rect up amount of farthest corner to collide
    x1 += closer_collide[0] - farthest_corner[0]
    y1 += closer_collide[1] - farthest_corner[1]

    return (x1, y1, w1, h1)


class Game:
    def __init__(self, screen: pygame.surface.Surface):
        self.player = Player()
        self.screen = screen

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
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            self.player.jump()
