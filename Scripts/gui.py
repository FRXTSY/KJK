import pygame
import sys

def show_menu(screen):

    title_font = pygame.font.SysFont(None, 80)
    button_font = pygame.font.SysFont(None, 50)

    width = screen.get_width()
    height = screen.get_height()


    while True:

        screen.fill((30,30,30))

        title = title_font.render("2D Dungeon", True, (255,255,255))
        title_rect = title.get_rect(center=(width/2, height/3))
        screen.blit(title,title_rect)

        mouse = pygame.mouse.get_pos()

        button_width = 200
        button_height = 70

        play_button = pygame.Rect(
            width / 2 - button_width / 2,
            height / 2,
            button_width,
            button_height
        )

        pygame.draw.rect(screen,(0,150,0), play_button)

        text = button_font.render("Játék", True, (255,255,255))
        text_rect = text.get_rect(center=play_button.center)
        screen.blit(text,text_rect)

        for event in pygame.event.get():

            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if event.type == pygame.MOUSEBUTTONDOWN:
                if play_button.collidepoint(mouse):
                    return

        pygame.display.update()