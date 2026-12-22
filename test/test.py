import pygame
from pygame.locals import *

def main():
    pygame.init()
    TITLE_FONT = pygame.font.SysFont("Times New Roman", 30)
    screen = pygame.display.set_mode((150, 50))
    pygame.display.set_caption('Basic Pygame program')

    background = pygame.Surface(screen.get_size())
    background = background.convert()
    background.fill((250, 250, 250))

    text = TITLE_FONT.render("Hello There", 1, (10, 10, 10))
    textpos = text.get_rect()
    textpos.centerx = background.get_rect().centerx
    background.blit(text, textpos)

    screen.blit(background, (0, 0))
    pygame.display.flip()

    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                return

            screen.blit(background, (0,0))
            pygame.display.flip()


if __name__ == '__main__':
    main()
