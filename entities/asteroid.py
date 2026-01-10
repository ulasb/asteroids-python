import pygame
import random
import math
from entities.base_entity import BaseEntity
from utils.constants import ASTEROID_SIZES, ASTEROID_SPEED_MIN, ASTEROID_SPEED_MAX
from utils.geometry import get_asteroid_shape

class Asteroid(BaseEntity):
    def __init__(self, x, y, size):
        radius = ASTEROID_SIZES[size]["radius"]
        super().__init__(x, y, radius, (200, 200, 200))
        self.size = size
        self.shape = get_asteroid_shape(radius)
        
        # Random velocity
        angle = random.uniform(0, 360)
        speed = random.uniform(ASTEROID_SPEED_MIN, ASTEROID_SPEED_MAX)
        rad = math.radians(angle)
        self.velocity = pygame.Vector2(math.cos(rad), math.sin(rad)) * speed
        
        # Random rotation speed
        self.rotation_speed = random.uniform(-50, 50)

    def update(self, dt):
        self.rotation += self.rotation_speed * dt
        super().update(dt)

    def split(self):
        if self.size <= 1:
            return []
        
        # Return two smaller asteroids
        new_size = self.size - 1
        return [
            Asteroid(self.pos.x, self.pos.y, new_size),
            Asteroid(self.pos.x, self.pos.y, new_size)
        ]
