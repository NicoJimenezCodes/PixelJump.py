import pygame, random
from player import Player

class Enemy(pygame.sprite.Sprite):

    def __init__(self, pos):
        global pos_x, pos_y
        super().__init__()
        self.image = pygame.image.load("graphics/enemy/enemyfinal.png")
        self.rect = self.image.get_rect(topleft=pos)

        pos_x = self.rect.x
        pos_y = self.rect.y


    def update(self):
        self.rect.x += random.randint(-2, 2)
        self.rect.y += random.randint(-2, 2)


