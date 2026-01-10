import pygame
import random
import math
from utils.constants import WHITE

class Particle:
    def __init__(self, x, y):
        self.pos = pygame.Vector2(x, y)
        angle = random.uniform(0, 360)
        speed = random.uniform(50, 200)
        rad = math.radians(angle)
        self.velocity = pygame.Vector2(math.cos(rad), math.sin(rad)) * speed
        self.lifetime = random.uniform(0.5, 1.0)
        self.color = WHITE

    def update(self, dt):
        self.pos += self.velocity * dt
        self.lifetime -= dt
        # Fade out
        alpha = max(0, int(255 * (self.lifetime / 1.0)))
        return alpha > 0

    def draw(self, screen):
        pygame.draw.circle(screen, self.color, (int(self.pos.x), int(self.pos.y)), 1)

class ParticleSystem:
    def __init__(self):
        self.particles = []

    def emit(self, x, y, count=10):
        for _ in range(count):
            self.particles.append(Particle(x, y))

    def update(self, dt):
        self.particles = [p for p in self.particles if p.update(dt)]

    def draw(self, screen):
        for p in self.particles:
            p.draw(screen)
