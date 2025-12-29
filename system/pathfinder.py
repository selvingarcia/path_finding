from pathfinding.core.diagonal_movement import DiagonalMovement #type: ignore
from pathfinding.core.grid import Grid#type: ignore
from pathfinding.finder.a_star import AStarFinder#type: ignore
import pygame
from math import ceil
from entities.select import Select
from entities.background import matrix
from settings import COLORS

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
        

    def create_path(self):
        start_x,start_y = [1,1]
        self.start = self.grid.node(start_x, start_y)

        end_x , end_y = self.column, self.row

        self.end = self.grid.node(end_x, end_y)
        self.finder = AStarFinder(diagonal_movement=DiagonalMovement.always)
        self.path, self.runs = self.finder.find_path(self.start, self.end, self.grid)

    def draw_points(self):
        if self.path:
            points = []
            for path in self.path:
                print(f"x {path.x} y {path.y}")
                points.append((path.x * 33, path.y * 33))
            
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

    def update(self):
        self.select.update((self.column*32, self.row*32))
        self.draw_points()





