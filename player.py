import pygame

class Player:
    def __init__(self, x, y, size = 50, speed = 5):
        self.x = x 
        self.y = y
        self.size = size
        self.speed = speed
        self.color = (0, 200, 0)

    def move(self, keys):
        if keys[pygame.K_a]:
            self.x -= self.speed
        if keys[pygame.K_d]:
            self.x += self.speed
        if keys[pygame.K_w]:
            self.y -= self.speed
        if keys[pygame.K_s]:
            self.y += self.speed

    def draw(self, screen):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.size, self.size))
         
