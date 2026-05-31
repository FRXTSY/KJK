import pygame
import sys
from Scripts.player import Player
from Scripts.load import show_loading
from Scripts.gui import show_menu


pygame.init()

screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
pygame.display.set_caption("2D Dungeon Proba 2")

clock = pygame.time.Clock()

show_loading(screen)

show_menu(screen)

player = Player(400, 300)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False

    keys = pygame.key.get_pressed()

    player.move(keys)

    screen.fill((255, 255, 255))

    player.draw(screen)

    pygame.display.update()
    clock.tick(60)
    
pygame.quit()
sys.exit()