
import pygame

class Roomba(pygame.sprite.Sprite):

    def __init__(self):
        super().__init__()
        self.screen = pygame.display.get_surface()
        self.image = pygame.image.load("assets/roomba.png")
        self.rect = self.image.get_rect(center=(60,60))

        self.direction = pygame.math.Vector2(0,0)
        self.pos = self.rect.center
        self.speed = 1.4

        self.path=[]

        self.last_coordinate = ()

        self.collision_object_list = []


    @property
    def coordinate(self):
        x,y = self.pos
        x = x//32
        y = y //32
        return x,y
    
    def set_path(self, path):
        self.path = path
        self.collision_object_list = []
        self.collision_rect()
        self.get_direction()

    def collision_rect(self):
        if self.path:
            for path in self.path:
                print(path)
                x,y = (path.x*32 + 16), (path.y*32 + 16)
                rect = pygame.Rect((x-2,y-2),(4,4))
                self.collision_object_list.append(rect)
            print(self.collision_object_list)
            print(self.collision_object_list[0].center)
    def get_direction(self):        
        if self.collision_object_list:
            start = pygame.Vector2(self.pos)
            end = pygame.Vector2(self.collision_object_list[0].center)
            self.direction = (end-start).normalize()
        else:
            self.direction = pygame.Vector2(0,0)
            self.path = []
            
    def check_collision(self):
        if self.collision_object_list:
            if self.rect.colliderect(self.collision_object_list[0]):
                self.collision_object_list.pop(0)
                self.get_direction()
    
    def draw(self):
        self.screen.blit(self.image, self.rect)
    
    def update(self):
        self.pos += self.direction * self.speed
        self.rect.center = self.pos
        self.check_collision()
