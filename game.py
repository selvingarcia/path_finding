import pygame
from sys import exit
from settings import *
from system.write_text import WriteText

#entities
from entities.background import Background, matrix

from system.pathfinder import Pathfinder #type: ignore

class Game:
    def __init__(self) -> None:
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        self.clock = pygame.time.Clock()
        self.loop = True
        #pathfinder
        self.pathfinder = Pathfinder(matrix) # fix this!
        
        #entities
        self.background = Background("assets/map.png", (0,0))
        #debug
        self.debug_fps = WriteText(self.screen, "FPS: ", (0,0))
        self.debug_mouse_pos = WriteText(self.screen, "(0,0)", (0,30))

    def main(self):

        while self.loop:
            self.events()
            self.screen.fill(BACKGROUND)
            
            self.extra_code()
            self.draw()
            self.update()


            pygame.display.update()
            self.clock.tick(FPS)

    def extra_code(self):
        self.fps = self.clock.get_fps()


    def draw(self):
        self.background.draw()
        self.debug_fps.draw()
        self.debug_mouse_pos.draw()
        self.pathfinder.draw()
            
    def update(self):
        self.debug_fps.update(f"FPS: {int(self.fps)}")
        self.debug_mouse_pos.update(f"Matrix position {str(self.pathfinder.mouse_pos_tiled)}")

        #send pos mouse to pathfinder
        self.pathfinder.mouse_pos_tiled=pygame.mouse.get_pos()
        self.pathfinder.update()

    def events(self):
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
            if event.type == pygame.MOUSEBUTTONUP:
                if event.button == 1:
                    self.pathfinder.create_path()
