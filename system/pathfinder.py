from pathfinding.core.diagonal_movement import DiagonalMovement #type: ignore
from pathfinding.core.grid import Grid#type: ignore
from pathfinding.finder.a_star import AStarFinder#type: ignore
import pygame
from math import ceil
from entities.select import Select
from entities.background import matrix

class Pathfinder:
    def __init__(self, matrix, start:tuple, end:tuple):
        self.screen = pygame.display.get_surface()
        self.grid = Grid(matrix = matrix)
        self.start = self.grid.node(*start)
        self.end = self.grid.node(*end)
        self.finder = AStarFinder(diagonal_movement=DiagonalMovement.always)
        self.path, self.runs = self.finder.find_path(self.start, self.end, self.grid)
        self.mouse_pos = 0
        #matrix position
        self.row = 0
        self.column = 0

        #selection module
        self.select = Select("assets/selection.png")
        

    @property
    def mouse_pos_tiled(self):
        return (self.row, self.column)

    @mouse_pos_tiled.setter
    def mouse_pos_tiled(self, pos):
        self.mouse_pos = pos
        x,y = pos
        self.column = ceil(x/32) - 1
        self.row = ceil(y/32) - 1

        #TODO: fix cannot pass so the figure cant move 
        #TODO: also use max and min instead of elifs 

        if self.row < 1: 
            self.row = 1
        elif self.row > 22:
            self.row = 22

        if self.column < 1: 
            self.column = 1
        elif self.column > 39:
            self.column = 39

    def draw(self):
        self.select.draw()

    def update(self):
        if matrix[self.row][self.column] == 1:
            print("can pass")
        else:
            print("cannot pass")
        print(self.row, self.column)

        self.select.update((self.column*32, self.row*32))



