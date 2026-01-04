from pathfinding.core.diagonal_movement import DiagonalMovement #type: ignore
from pathfinding.core.grid import Grid#type: ignore
from pathfinding.finder.a_star import AStarFinder#type: ignore
import pygame
from math import ceil
from entities.select import Select
from entities.background import matrix
from settings import COLORS
from entities.roomba import Roomba

class Pathfinder:

    def __init__(self, matrix): #start:tuple, end:tuple):
        self.screen = pygame.display.get_surface()
        self.grid = Grid(matrix = matrix)
        self.path = None
        self.mouse_pos = 0
        #matrix position
        self.row = 0
        self.column = 0

        self.last_column = 0
        self.last_row = 0

        #selection module
        self.select = Select("assets/selection.png")

        #roomba
        self.roomba = pygame.sprite.GroupSingle(Roomba())
        self.roomba_path = self.roomba.sprite

    def create_path(self):
        start_x,start_y = self.roomba.sprite.coordinate
        self.start = self.grid.node(int(start_x), int(start_y))

        end_x , end_y = self.column, self.row

        self.end = self.grid.node(end_x, end_y)
        self.finder = AStarFinder(diagonal_movement=DiagonalMovement.always)
        self.path, self.runs = self.finder.find_path(self.start, self.end, self.grid)
        #prueba
        self.roomba_path.set_path(self.path)
        # self.roomba.sprite.get_direction()
    def draw_points(self):
        if self.path:
            points = []
            for path in self.path:
                x,y = (path.x * 32 + 16), (path.y * 32 + 16)
                points.append((x, y))
                pygame.draw.circle(self.screen,COLORS.get("grape", "blue"), (x,y), 2)
            
            pygame.draw.lines(self.screen, COLORS.get("grape", "blue"), False, points,5)


    @property   
    def mouse_pos_tiled(self):
        return (self.row, self.column)

    @mouse_pos_tiled.setter
    def mouse_pos_tiled(self, pos):
  

        self.mouse_pos = pos
        x,y = pos

        self.column = ceil(x/32) - 1
        self.row = ceil(y/32) - 1


        if matrix[self.row][self.column]:
            self.last_column = self.column
            self.last_row = self.row
        else:
            self.column = self.last_column
            self.row = self.last_row

        if self.row < 1: 
            self.row = self.last_row
        elif self.row > 22:
            self.row = self.last_row

        if self.column < 1: 
            self.column = self.last_column
        elif self.column > 39:
            self.column = self.last_column


    def draw(self):
        self.select.draw()
        self.roomba.draw(self.screen)

    def update(self):
        self.select.update((self.column*32, self.row*32))
        self.draw_points()
        self.roomba.sprite.update()





