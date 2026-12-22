import pygame

from Game import Game
from Settings import (
    COLORS,
    DEBUG_SHOWGAMEDETAILS,
    SCREEN_HEIGHT,
    SCREEN_WIDTH,
)

# pygame setup
pygame.init()
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()
running = True
dt = 0.00001

FPS_FONT = pygame.font.SysFont("monospace", 16)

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
    game.prebehavior()

    game.draw(dt)
    game.handle_physics(dt)

    if DEBUG_SHOWGAMEDETAILS:
        fps_text = FPS_FONT.render(f"{1 / dt:.2f}FPS", True, "black")
        playerpos_text = FPS_FONT.render(
            f"Player: ({game.player.x:.2f}, {game.player.y:.2f})", True, "black"
        )
        screen.blit(fps_text, (SCREEN_WIDTH - fps_text.get_width() - 10, 10))
        screen.blit(
            playerpos_text,
            (
                SCREEN_WIDTH - playerpos_text.get_width() - 10,
                10 + fps_text.get_height() + 5,
            ),
        )

    # flip() the display to put your work on screen
    pygame.display.flip()

    dt = clock.tick(60) / 1000  # deltatime, time since last frame
    game.dt = dt

pygame.quit()
