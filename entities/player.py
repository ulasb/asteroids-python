import pygame
import math
from entities.base_entity import BaseEntity
from utils.constants import (
    PLAYER_RADIUS, PLAYER_ROTATION_SPEED, PLAYER_ACCELERATION, 
    PLAYER_FRICTION, WHITE
)
from utils.geometry import get_player_shape, transform_polygon
from utils.sounds import get_sound_manager

class Player(BaseEntity):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS, (255, 255, 255))
        self.shape = get_player_shape()
        self.rotation = -90 # Start pointing up

    def update(self, dt):
        keys = pygame.key.get_pressed()
        
        # Rotation
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rotation -= PLAYER_ROTATION_SPEED * dt
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rotation += PLAYER_ROTATION_SPEED * dt
            
        # Thrust
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            # Direction vector based on rotation
            rad = math.radians(self.rotation)
            thrust = pygame.Vector2(math.cos(rad), math.sin(rad))
            self.velocity += thrust * PLAYER_ACCELERATION * dt
            get_sound_manager().play("thrust")
        
        # Apply friction
        self.velocity *= PLAYER_FRICTION
        
        super().update(dt)

    def draw(self, screen):
        super().draw(screen)
        
        # Draw thrust flame
        keys = pygame.key.get_pressed()
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            # Flame is a smaller triangle at the back
            flame_shape = [
                (-5, 0),
                (-12, 5),
                (-18, 0),
                (-12, -5)
            ]
            points = transform_polygon(flame_shape, self.pos, self.rotation)
            pygame.draw.polygon(screen, (255, 100, 0), points, 2)
