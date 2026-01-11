# Asteroids Python Clone

A Python clone of the classic Asteroids game, inspired by the Perl implementation at [FROGGS/Games-Asteroids](https://github.com/FROGGS/Games-Asteroids).

## Features
- **Classic Vector Style**: White wireframe graphics on a black background.
- **Progressive Waves**: Levels increase in difficulty with faster asteroids and more frequent enemy sightings.
- **Physics**: Wrap-around screen movement, linear momentum, and friction.
- **Enemies**: Multi-sized asteroids that split when hit and a hostile enemy saucer that shoots back.
- **Arcade Scoreboard**: Keep track of the top 10 scores, including the maximum level reached.
- **Controls**: Traditional tank-style controls (Rotate and Thrust).

## Controls
- **W / Up Arrow**: Thrust
- **A / Left Arrow**: Rotate Left
- **D / Right Arrow**: Rotate Right
- **Space**: Fire
- **R**: Restart (after Game Over)

## Installation
Requires Python 3 and Pygame.

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the game:
   ```bash
   python main.py
   ```

## Project Structure
- `main.py`: Game loop and collision logic.
- `entities/`: Game objects (Player, Asteroid, Bullet, EnemyShip).
- `utils/`: Constants and geometry helpers.
