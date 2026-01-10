import pygame

# Screen
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (100, 100, 100)

# Player
PLAYER_ROTATION_SPEED = 200  # degrees per second
PLAYER_ACCELERATION = 200
PLAYER_FRICTION = 0.99
PLAYER_RADIUS = 15

# Bullets
BULLET_SPEED = 500
BULLET_LIFETIME = 1.0  # seconds
MAX_BULLETS = 5

# Asteroids
ASTEROID_SPEED_MIN = 50
ASTEROID_SPEED_MAX = 150
ASTEROID_SIZES = {
    3: {"radius": 40, "points": 20},
    2: {"radius": 20, "points": 50},
    1: {"radius": 10, "points": 100}
}

# Enemy Ship
ENEMY_SHIP_SPEED = 150
ENEMY_SHIP_INTERVAL = 15.0  # seconds between spawns
