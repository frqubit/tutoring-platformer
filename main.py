# Example file showing a basic pygame "game loop"
import pygame

from Game import Game
from Settings import COLORS, SCREEN_HEIGHT, SCREEN_WIDTH, TILE_SIZE

# pygame setup
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
running = True
dt = 0.00001

game = Game(screen)

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        else:
            game.handle_event(event)

    # fill the screen with a color to wipe away anything from last frame
    screen.fill(COLORS["sky"])

    # RENDER YOUR GAME HERE
    game.draw(dt)
    game.handle_physics(dt)

    # flip() the display to put your work on screen
    pygame.display.flip()

    dt = clock.tick(60) / 1000  # deltatime, time since last frame

pygame.quit()
