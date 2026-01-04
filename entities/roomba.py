
import pygame

class Roomba(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()
        self.screen = pygame.display.get_surface()
        self.image = pygame.image.load("assets/roomba.png")
        self.rect = self.image.get_rect(center=(60,60))

        self.direction = pygame.math.Vector2(0,0)
        self.pos = self.rect.center
        self.speed = 0.6

        self.path=[]

    @property
    def coordinate(self):
        x,y = self.pos
        x = x//32
        y = y //32
        return x,y