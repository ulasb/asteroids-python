import pygame
import math
from entities.base_entity import BaseEntity
from utils.constants import (
    BULLET_SPEED, BULLET_LIFETIME, WHITE, SCREEN_WIDTH, SCREEN_HEIGHT
)

class Bullet(BaseEntity):
    def __init__(self, x, y, angle, color=(255, 255, 255)):
        super().__init__(x, y, 2, color)
        rad = math.radians(angle)
        self.velocity = pygame.Vector2(math.cos(rad), math.sin(rad)) * BULLET_SPEED
        self.lifetime = BULLET_LIFETIME

    def update(self, dt):
        self.lifetime -= dt
        super().update(dt, wrap=False)
        
        # Kill if off screen
        if self.pos.x < 0 or self.pos.x > SCREEN_WIDTH or \
           self.pos.y < 0 or self.pos.y > SCREEN_HEIGHT:
            self.lifetime = 0

    def is_dead(self):
        return self.lifetime <= 0

    def draw(self, screen):
        # Bullets are just small circles or lines
        pygame.draw.circle(screen, self.color, (int(self.pos.x), int(self.pos.y)), self.radius)
