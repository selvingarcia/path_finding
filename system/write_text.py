import pygame
from settings import *

class WriteText:
    def __init__(self,screen, text, pos, color=COLORS["pink"]) -> None:
        self.screen = screen
        self.color = color
        self.font = pygame.font.Font(None, 30)
        self.font_surf = self.font.render(text, True, color)
        self.text_rect = self.font_surf.get_rect(topleft=pos)

    def draw(self):
        self.screen.blit(self.font_surf, self.text_rect)

    def update(self, text):
        self.font_surf = self.font.render(text, True, self.color)
