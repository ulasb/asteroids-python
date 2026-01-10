import pygame
import random
import math
from entities.base_entity import BaseEntity
from utils.constants import ENEMY_SHIP_SPEED, SCREEN_WIDTH, WHITE
from entities.bullet import Bullet

class EnemyShip(BaseEntity):
    def __init__(self, y):
        # Determine starting side
        side = random.choice([-1, 1])
        x = 0 if side == 1 else SCREEN_WIDTH
        super().__init__(x, y, 15, (150, 255, 150)) # Light green saucer
        
        self.velocity = pygame.Vector2(side * ENEMY_SHIP_SPEED, 0)
        self.shoot_timer = 0
        self.shoot_interval = 2.0 # seconds
        
        # Saucer shape
        self.shape = [
            (15, 0), (5, 5), (-5, 5), (-15, 0),
            (-5, -5), (5, -5), (15, 0), # Middle line
            (5, -5), (3, -10), (-3, -10), (-5, -5) # Top dome
        ]

    def update(self, dt, player_pos):
        self.pos += self.velocity * dt
        
        # Shoot towards player
        self.shoot_timer += dt
        bullet = None
        if self.shoot_timer >= self.shoot_interval:
            self.shoot_timer = 0
            bullet = self.shoot(player_pos)
            
        return bullet

    def shoot(self, target_pos):
        # Calculate angle to player
        direction = target_pos - self.pos
        angle = math.degrees(math.atan2(direction.y, direction.x))
        # Add some inaccuracy
        angle += random.uniform(-10, 10)
        return Bullet(self.pos.x, self.pos.y, angle, (150, 255, 150))

    def is_off_screen(self):
        return self.pos.x < -20 or self.pos.x > SCREEN_WIDTH + 20

    def draw(self, screen):
        # Draw the saucer using lines since it's not a single closed polygon in my definition
        # Actually, I'll just use the base draw if I can define it as a polygon, 
        # but saucers are often multiple shapes.
        # Let's just use a simple polygon for now.
        super().draw(screen)
