import pygame

class Select(pygame.sprite.Sprite):
    def __init__(self, path,pos=(0,0) ) -> None:
        super().__init__()
        self.screen = pygame.display.get_surface()
        self.image = pygame.image.load(path).convert_alpha()
        self.rect = self.image.get_rect(topleft=pos)

    def update(self, pos):
        self.rect.topleft=pos

    def draw(self):
        self.screen.blit(self.image, self.rect)
