# Implementation Plan - Python Asteroids Clone

This project is a Python clone of the Perl-based Asteroids game found at [FROGGS/Games-Asteroids](https://github.com/FROGGS/Games-Asteroids).

## 1. Technology Stack
- **Language**: Python 3
- **Library**: `pygame` for rendering, input handling, and game loop.
- **Physics/Math**: `pygame.Vector2` for positions and velocities.

## 2. Component Structure
- `main.py`: Initializes Pygame, manages the main game loop, handles high-level state (menu, playing, game over), and manages collisions.
- `entities/`:
    - `base_entity.py`: Base class for all moving objects (position, velocity, rotation, wrap-around logic).
    - `player.py`: Player ship logic, input handling for thrust and rotation.
    - `bullet.py`: Small fast-moving entities fired by the player or enemies.
    - `asteroid.py`: Multi-sized irregular polygons that split when hit.
    - `enemy_ship.py`: Saucer-like enemy that moves across the screen and shoots.
- `utils/`:
    - `constants.py`: Screen dimensions, colors (white on black), physics constants.
    - `geometry.py`: Utility functions for polygon manipulation (rotation, translation) and collision detection.

## 3. Game Mechanics
- **Movement**: Wrap-around logic for all entities. Friction/Damping for the player ship.
- **Asteroids**: Start at size 3. When hit, split into two size 2 asteroids. Size 2 splits into size 1. Size 1 is destroyed.
- **Shooting**: Limited number of bullets on screen at once? Bullets have a limited "lifetime" or travel distance.
- **Collision**: Since the original uses polygon collision, I'll implement a simple circle-based collision first, and then upgrade to `pygame.mask` if needed for better accuracy on the irregular asteroids.

## 4. Visual Style
- White wireframe on black background.
- "Vibrant" touches: Maybe subtle glow effects or particle explosions (though the original is very retro).

## 5. Development Steps
1. Initialize project and `main.py` with a basic loop.
2. Implement `BaseEntity` with wrap-around logic.
3. Implement `Player` with controls.
4. Add `Asteroid` spawning and splitting.
5. Add `Bullet` firing and collisions.
6. Add Score and UI.
7. Add `EnemyShip`.
8. Polish visuals and sound (if applicable).
