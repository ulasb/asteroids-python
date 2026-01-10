import pygame
from utils.constants import SCREEN_WIDTH, SCREEN_HEIGHT
from utils.geometry import transform_polygon

class BaseEntity:
    def __init__(self, x, y, radius, color=(255, 255, 255)):
        self.pos = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius
        self.rotation = 0
        self.shape = [] # List of points relative to center
        self.color = color

    def update(self, dt, wrap=True):
        self.pos += self.velocity * dt
        
        if not wrap:
            return

        # Wrap around screen
        if self.pos.x < 0:
            self.pos.x = SCREEN_WIDTH
        elif self.pos.x > SCREEN_WIDTH:
            self.pos.x = 0
            
        if self.pos.y < 0:
            self.pos.y = SCREEN_HEIGHT
        elif self.pos.y > SCREEN_HEIGHT:
            self.pos.y = 0

    def draw(self, screen):
        if not self.shape:
            return
        
        points = transform_polygon(self.shape, self.pos, self.rotation)
        pygame.draw.polygon(screen, self.color, points, 2)

    def collides_with(self, other):
        distance = self.pos.distance_to(other.pos)
        return distance < (self.radius + other.radius)
