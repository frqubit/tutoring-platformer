import pygame

from Display import GameDisplay
from LevelParse import LevelParser
from Physics import move_rect_out_of_rect
from Player import Player
from Settings import (
    CAMERA_NOMOVE_RANGEX,
    CAMERA_NOMOVE_RANGEY,
    DEBUG_SHOWHITBOXES,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
    TILE_SIZE,
)


class Game:
    def __init__(self, screen: pygame.surface.Surface):
        self.screen = screen
        self.display = GameDisplay(self)

        self.set_level_to("level1")

    def set_level_to(self, levelname: str):
        # bottom left of camera
        self.player = Player()
        self.camera_x = 0
        self.camera_y = 0

        self.prev_playerpos = None
        self.winmarker = False

        self.dt = 0.001

        self.leveldata = LevelParser.parse(levelname)
        self.player.xspawn = self.leveldata.xspawn
        self.player.yspawn = self.leveldata.yspawn

        self.player.respawn()

    def get_coordinate_on_screen(self, x, y):
        return [
            (x - self.camera_x) * TILE_SIZE,
            SCREEN_HEIGHT - TILE_SIZE * (y - self.camera_y),
        ]

    def get_coordinate_from_screen(self, screen_coord):
        return [
            (screen_coord[0] / TILE_SIZE) + self.camera_x,
            -(screen_coord[1] - SCREEN_HEIGHT) / TILE_SIZE + self.camera_y,
        ]

    def prebehavior(self):
        if self.winmarker:
            if self.leveldata.nextlevel is None:
                print("warn: trying to go to next level but next level is not set")
                self.winmarker = False
            else:
                print(f"Loading {self.leveldata.nextlevel}")
                self.set_level_to(self.leveldata.nextlevel)

    def draw(self, dt):
        self.leveldata.tiles = [
            tile for tile in self.leveldata.tiles if not tile.destroymark
        ]

        for tile in self.leveldata.tiles:
            tile.tick(dt)
            if tile.tiletype["color"] != "invisible":
                tile.draw(self)
            if (
                not ("collide" in tile.tiletype and not tile.tiletype["collide"])
                and DEBUG_SHOWHITBOXES
            ):
                self.display.rect("red", tile.get_hitbox(), width=1)

        self.player.draw(self)

    def move_camera(self):
        player_pos = self.get_coordinate_on_screen(self.player.x, self.player.y)

        if player_pos[0] > (SCREEN_WIDTH / 2 + CAMERA_NOMOVE_RANGEX):
            self.camera_x += (
                player_pos[0] - (SCREEN_WIDTH / 2 + CAMERA_NOMOVE_RANGEX)
            ) / TILE_SIZE

        if player_pos[0] < (SCREEN_WIDTH / 2 - CAMERA_NOMOVE_RANGEX):
            self.camera_x += (
                player_pos[0] - (SCREEN_WIDTH / 2 - CAMERA_NOMOVE_RANGEX)
            ) / TILE_SIZE

        if player_pos[1] > (SCREEN_HEIGHT / 2 + CAMERA_NOMOVE_RANGEY):
            self.camera_y -= (
                player_pos[1] - (SCREEN_HEIGHT / 2 + CAMERA_NOMOVE_RANGEY)
            ) / TILE_SIZE

        if player_pos[1] < (SCREEN_HEIGHT / 2 - CAMERA_NOMOVE_RANGEY):
            self.camera_y -= (
                player_pos[1] - (SCREEN_HEIGHT / 2 - CAMERA_NOMOVE_RANGEY)
            ) / TILE_SIZE

        self.camera_x = max(
            0,
            min(
                self.camera_x,
                (self.leveldata.map_width * TILE_SIZE - SCREEN_WIDTH) / TILE_SIZE,
            ),
        )

        self.camera_y = max(
            0,
            min(self.camera_y, self.leveldata.map_height),
        )

    def handle_physics(self, dt):
        self.player.handle_physics(self, dt)
        self.move_camera()

        self.prev_playerpos = (self.player.x, self.player.y)

    def win_level(self):
        self.winmarker = True

    # returns true if the player died and respawned
    def damage_player(self, damage_amount: str | int) -> bool:
        if isinstance(damage_amount, str) and damage_amount.lower() == "infinity":
            self.player.respawn()
            return True

        if isinstance(damage_amount, int):
            self.player.damage(damage_amount)

        if self.player.health <= 0:
            self.player.respawn()
            return True

        return False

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
        damaging_tiles = []

        # Check all of the tiles for a collision
        for tile in self.leveldata.tiles:
            tile_hitbox = tile.get_hitbox()
            tile_pos = self.get_coordinate_on_screen(tile_hitbox[0], tile_hitbox[1])
            if (
                player_pos[0] > tile_pos[0] - TILE_SIZE
                and player_pos[0] < tile_pos[0] + tile_hitbox[2] * TILE_SIZE
                and player_pos[1] > tile_pos[1] - TILE_SIZE
                and player_pos[1] < tile_pos[1] + tile_hitbox[3] * TILE_SIZE
            ):
                if "damage" in tile.tiletype:
                    # Handle this later
                    damaging_tiles.append(tile)
                    continue

                tile.on_touch(self)

                # skip collide false tiles
                if "collide" in tile.tiletype and not tile.tiletype["collide"]:
                    continue

                any_collides = True
                # move the player out
                new_playerrect = move_rect_out_of_rect(
                    (prev_player_pos[0], prev_player_pos[1], TILE_SIZE, TILE_SIZE),
                    (player_pos[0], player_pos[1], TILE_SIZE, TILE_SIZE),
                    (
                        tile_pos[0],
                        tile_pos[1],
                        tile_hitbox[2] * TILE_SIZE,
                        tile_hitbox[3] * TILE_SIZE,
                    ),
                )
                player_pos = (new_playerrect[0], new_playerrect[1])

        for tile in damaging_tiles:
            any_collides = True
            # Recheck for collision, may not be colliding anymore
            tile_hitbox = tile.get_hitbox()
            tile_pos = self.get_coordinate_on_screen(tile_hitbox[0], tile_hitbox[1])
            if (
                player_pos[0] > tile_pos[0] - TILE_SIZE
                and player_pos[0] < tile_pos[0] + tile_hitbox[2] * TILE_SIZE
                and player_pos[1] > tile_pos[1] - TILE_SIZE
                and player_pos[1] < tile_pos[1] + tile_hitbox[3] * TILE_SIZE
            ):
                tile.on_touch(self)

                if self.damage_player(tile.tiletype["damage"]):
                    # the player is dead and back at the respawn point
                    return True

                new_playerrect = move_rect_out_of_rect(
                    (prev_player_pos[0], prev_player_pos[1], TILE_SIZE, TILE_SIZE),
                    (player_pos[0], player_pos[1], TILE_SIZE, TILE_SIZE),
                    (
                        tile_pos[0],
                        tile_pos[1],
                        tile_hitbox[2] * TILE_SIZE,
                        tile_hitbox[3] * TILE_SIZE,
                    ),
                )
                player_pos = (new_playerrect[0], new_playerrect[1])

        new_playerpos = self.get_coordinate_from_screen(player_pos)

        # restrict player x to inside map bounds
        self.player.x = max(0, min(new_playerpos[0], self.leveldata.map_width - 1))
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
