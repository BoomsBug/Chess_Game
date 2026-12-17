
import pygame
from pygame.locals import *

pygame.init()

WIDTH = 1000
HEIGHT = 1000
screen = pygame.display.set_mode([WIDTH, HEIGHT])

clock = pygame.time.Clock()
fps = 60

# Window Title
pygame.display.set_caption("Two player Chess")

font = pygame.font.Font('freesansbold.ttf', 20)
big_font = pygame.font.Font('freesansbold.ttf', 40)

white_pieces = ['rook', 'knight', 'bishop', 'king', 'queen', 'bishop', 'knight', 'rook']
black_pieces = ['rook', 'knight', 'bishop', 'king', 'queen', 'bishop', 'knight', 'rook']

black_queen = pygame.image.load('assets/black queen.png')
black_queen = pygame.transform.scale(black_queen, (80, 80))
black_queen_rect = black_queen.get_rect()
black_queen_rect.center = 80//2, 80//2

# Game Loop
running = True
moving = False
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            raise SystemExit

        elif event.type == MOUSEBUTTONDOWN:
            if black_queen_rect.collidepoint(event.pos):
                moving = True

        # Set moving as False if you want to move the image only with the mouse click
        elif event.type == MOUSEBUTTONUP:
            moving = False

            # Make your image move continuously
        elif event.type == MOUSEMOTION and moving:
            black_queen_rect.move_ip(event.rel)

    # Fill display with solid colour
    screen.fill("dark grey")

    # Set image on screen
    screen.blit(black_queen, black_queen_rect)

    pygame.display.flip()  # Refresh on-screen display
    clock.tick(fps)        # wait until next frame (60 fps)
pygame.quit()