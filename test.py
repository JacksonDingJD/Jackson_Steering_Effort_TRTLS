import pygame, sys, random
from pygame.locals import *

pygame.init()

# Colours
BACKGROUND = (255, 255, 255)

# Game Setup
FPS = 60
fpsClock = pygame.time.Clock()
WINDOW_WIDTH = 400
WINDOW_HEIGHT = 300

WINDOW = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption('My Game!')


# The main function that controls the game
def main():
    looping = True

    # The main game loop
    while looping:
        # Get inputs

        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()

        # Processing
        rectangle1 = pygame.Rect(10, 30, 50, 70)
        RED = (255, 30, 70)
        pygame.draw.rect(WINDOW, RED, rectangle1)

        # This section will be built out later

        # Render elements of the game
        WINDOW.fill(BACKGROUND)
        pygame.display.update()
        fpsClock.tick(FPS)


main()