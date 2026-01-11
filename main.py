import pygame
import random
import sys
from utils.constants import (
    SCREEN_WIDTH, SCREEN_HEIGHT, FPS, BLACK, WHITE
)
from entities.player import Player
from entities.asteroid import Asteroid
from entities.bullet import Bullet
from entities.enemy_ship import EnemyShip
from entities.particles import ParticleSystem
from utils.constants import ENEMY_SHIP_INTERVAL
from utils.high_scores import (
    load_high_scores, save_high_scores, check_high_score, add_high_score
)
from utils.sounds import get_sound_manager

STATE_PLAYING = "playing"
STATE_GAME_OVER = "game_over"
STATE_NAME_ENTRY = "name_entry"
STATE_HIGH_SCORES = "high_scores"

class Game:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Asteroids Python Clone")
        self.clock = pygame.time.Clock()
        self.sounds = get_sound_manager()
        self.high_scores = load_high_scores()
        self.state = STATE_PLAYING
        self.reset_game()

    def reset_game(self):
        self.state = STATE_PLAYING
        self.player = Player(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.bullets = []
        self.enemy_bullets = []
        self.asteroids = []
        self.enemy_ship = None
        self.enemy_spawn_timer = 0
        self.particles = ParticleSystem()
        self.score = 0
        self.level = 1
        self.name_entry = [0, 0, 0] # Indices for AAA
        self.name_char_index = 0
        self.chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 "
        self.game_over = False
        
        self.start_level()

    def start_level(self):
        # Clear existing entities if needed
        self.bullets = []
        self.enemy_bullets = []
        self.asteroids = []
        self.enemy_ship = None
        
        # Spawn asteroids based on level
        num_asteroids = 2 + self.level # Start with 3 at lvl 1
        for _ in range(num_asteroids):
            self.spawn_asteroid()

    def spawn_asteroid(self):
        # Speed increases with level
        speed_multiplier = 1.0 + (self.level - 1) * 0.2
        # Spawn away from player
        while True:
            x = random.randint(0, SCREEN_WIDTH)
            y = random.randint(0, SCREEN_HEIGHT)
            spawn_pos = pygame.Vector2(x, y)
            if spawn_pos.distance_to(self.player.pos) > 100:
                self.asteroids.append(Asteroid(x, y, 3, speed_multiplier))
                break

    def handle_input(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_q:
                    pygame.quit()
                    sys.exit()

                if self.state == STATE_GAME_OVER:
                    if event.key == pygame.K_r:
                        self.reset_game()
                    if event.key == pygame.K_h:
                        self.state = STATE_HIGH_SCORES
                elif self.state == STATE_NAME_ENTRY:
                    self.handle_name_entry(event)
                elif self.state == STATE_HIGH_SCORES:
                    if event.key == pygame.K_r or event.key == pygame.K_SPACE:
                        self.reset_game()
                elif self.state == STATE_PLAYING:
                    if event.key == pygame.K_SPACE:
                        self.fire_bullet()

    def handle_name_entry(self, event):
        if event.key == pygame.K_UP:
            self.name_entry[self.name_char_index] = (self.name_entry[self.name_char_index] - 1) % len(self.chars)
        elif event.key == pygame.K_DOWN:
            self.name_entry[self.name_char_index] = (self.name_entry[self.name_char_index] + 1) % len(self.chars)
        elif event.key == pygame.K_LEFT:
            self.name_char_index = (self.name_char_index - 1) % 3
        elif event.key == pygame.K_RIGHT:
            self.name_char_index = (self.name_char_index + 1) % 3
        elif event.key == pygame.K_RETURN:
            name = "".join([self.chars[i] for i in self.name_entry])
            self.high_scores = add_high_score(name, self.score, self.level, self.high_scores)
            save_high_scores(self.high_scores)
            self.state = STATE_HIGH_SCORES

    def fire_bullet(self):
        self.bullets.append(Bullet(self.player.pos.x, self.player.pos.y, self.player.rotation))
        self.sounds.play("fire")

    def update(self, dt):
        if self.state != STATE_PLAYING:
            return

        self.player.update(dt)
        
        # Update player bullets
        for bullet in self.bullets[:]:
            bullet.update(dt)
            if bullet.is_dead():
                self.bullets.remove(bullet)

        # Update enemy bullets
        for bullet in self.enemy_bullets[:]:
            bullet.update(dt)
            if bullet.is_dead():
                self.enemy_bullets.remove(bullet)

        for asteroid in self.asteroids:
            asteroid.update(dt)

        # Update enemy ship
        self.update_enemy_ship(dt)

        # Update particles
        self.particles.update(dt)

        self.check_collisions()
        
        # Spawn new asteroids if all are destroyed
        if not self.asteroids:
            self.level += 1
            self.start_level()

    def check_collisions(self):
        # Bullet - Asteroid collisions
        for bullet in self.bullets[:]:
            for asteroid in self.asteroids[:]:
                if bullet.collides_with(asteroid):
                    if bullet in self.bullets:
                        self.bullets.remove(bullet)
                    self.asteroids.remove(asteroid)
                    self.score += [0, 100, 50, 20][asteroid.size]
                    self.particles.emit(asteroid.pos.x, asteroid.pos.y, 15)
                    self.sounds.play("explosion")
                    
                    new_asteroids = asteroid.split()
                    self.asteroids.extend(new_asteroids)
                    break

        # Bullet - EnemyShip collisions
        if self.enemy_ship:
            for bullet in self.bullets[:]:
                if bullet.collides_with(self.enemy_ship):
                    if bullet in self.bullets:
                        self.bullets.remove(bullet)
                    self.particles.emit(self.enemy_ship.pos.x, self.enemy_ship.pos.y, 20)
                    self.sounds.play("explosion")
                    self.enemy_ship = None
                    self.score += 200
                    break

        # Enemy Bullet collisions
        for bullet in self.enemy_bullets[:]:
            if self.player.collides_with(bullet):
                self.trigger_game_over()
                break
            for asteroid in self.asteroids[:]:
                if bullet.collides_with(asteroid):
                    if bullet in self.enemy_bullets:
                        self.enemy_bullets.remove(bullet)
                    self.asteroids.remove(asteroid)
                    self.particles.emit(asteroid.pos.x, asteroid.pos.y, 10)
                    break

        # Player - Asteroid collisions
        if any(self.player.collides_with(a) for a in self.asteroids):
            self.trigger_game_over()

        # Player - EnemyShip collisions
        if self.enemy_ship and self.player.collides_with(self.enemy_ship):
            self.particles.emit(self.enemy_ship.pos.x, self.enemy_ship.pos.y, 30)
            self.trigger_game_over()

    def trigger_game_over(self):
        self.particles.emit(self.player.pos.x, self.player.pos.y, 30)
        self.sounds.play("explosion")
        if check_high_score(self.score, self.high_scores):
            self.state = STATE_NAME_ENTRY
        else:
            self.state = STATE_GAME_OVER

    def update_enemy_ship(self, dt):
        if self.enemy_ship:
            new_bullet = self.enemy_ship.update(dt, self.player.pos)
            if new_bullet:
                self.enemy_bullets.append(new_bullet)
            
            if self.enemy_ship.is_off_screen():
                self.enemy_ship = None
        else:
            self.enemy_spawn_timer += dt
            if self.enemy_spawn_timer >= max(5.0, ENEMY_SHIP_INTERVAL - self.level):
                self.enemy_spawn_timer = 0
                self.enemy_ship = EnemyShip(random.randint(50, SCREEN_HEIGHT - 50))

    def draw(self):
        self.screen.fill(BLACK)
        
        if self.state == STATE_PLAYING:
            self.player.draw(self.screen)
            for bullet in self.bullets:
                bullet.draw(self.screen)
            for bullet in self.enemy_bullets:
                bullet.draw(self.screen)
            for asteroid in self.asteroids:
                asteroid.draw(self.screen)
            if self.enemy_ship:
                self.enemy_ship.draw(self.screen)
        
        self.particles.draw(self.screen)
        self.draw_ui()
        pygame.display.flip()

    def draw_ui(self):
        font = pygame.font.SysFont("Arial", 24)
        score_text = font.render(f"Score: {self.score}", True, WHITE)
        level_text = font.render(f"Level: {self.level}", True, WHITE)
        self.screen.blit(score_text, (10, 10))
        self.screen.blit(level_text, (10, 40))

        if self.state == STATE_GAME_OVER:
            self.draw_game_over()
        elif self.state == STATE_NAME_ENTRY:
            self.draw_name_entry()
        elif self.state == STATE_HIGH_SCORES:
            self.draw_high_scores()

    def draw_game_over(self):
        font = pygame.font.SysFont("Arial", 64)
        text = font.render("GAME OVER", True, WHITE)
        rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        self.screen.blit(text, rect)
        
        small_font = pygame.font.SysFont("Arial", 24)
        retry_text = small_font.render("Press 'R' to Restart, 'H' for High Scores, or 'Q' to Quit", True, WHITE)
        retry_rect = retry_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
        self.screen.blit(retry_text, retry_rect)

    def draw_name_entry(self):
        font = pygame.font.SysFont("Arial", 48)
        text = font.render("NEW HIGH SCORE!", True, WHITE)
        rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 100))
        self.screen.blit(text, rect)
        
        prompt = font.render("ENTER YOUR NAME", True, WHITE)
        prompt_rect = prompt.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 40))
        self.screen.blit(prompt, prompt_rect)
        
        info_font = pygame.font.SysFont("Arial", 20)
        info = info_font.render("Use Arrows to select letters, RETURN to submit", True, (200, 200, 200))
        info_rect = info.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 120))
        self.screen.blit(info, info_rect)
        
        # Draw the 3 characters
        for i in range(3):
            char = self.chars[self.name_entry[i]]
            color = (255, 255, 0) if i == self.name_char_index else WHITE
            char_text = font.render(char, True, color)
            char_rect = char_text.get_rect(center=(SCREEN_WIDTH // 2 - 40 + i * 40, SCREEN_HEIGHT // 2 + 40))
            self.screen.blit(char_text, char_rect)
            
            if i == self.name_char_index:
                pygame.draw.line(self.screen, color, (char_rect.left, char_rect.bottom), (char_rect.right, char_rect.bottom), 2)

    def draw_high_scores(self):
        font = pygame.font.SysFont("Arial", 48)
        title = font.render("TOP 10 SCORES", True, WHITE)
        self.screen.blit(title, (SCREEN_WIDTH // 2 - 150, 50))
        
        small_font = pygame.font.SysFont("Arial", 24)
        for i, entry in enumerate(self.high_scores):
            y = 120 + i * 30
            name_text = small_font.render(f"{i+1}. {entry['name']}", True, WHITE)
            score_text = small_font.render(f"Score: {entry['score']}", True, WHITE)
            level_text = small_font.render(f"Lvl: {entry.get('level', 1)}", True, WHITE)
            self.screen.blit(name_text, (SCREEN_WIDTH // 2 - 180, y))
            self.screen.blit(score_text, (SCREEN_WIDTH // 2 - 20, y))
            self.screen.blit(level_text, (SCREEN_WIDTH // 2 + 120, y))
            
        prompt = small_font.render("Press 'SPACE' to Play Again", True, WHITE)
        self.screen.blit(prompt, (SCREEN_WIDTH // 2 - 120, SCREEN_HEIGHT - 50))

    def run(self):
        while True:
            dt = self.clock.tick(FPS) / 1000.0
            self.handle_input()
            self.update(dt)
            self.draw()

if __name__ == "__main__":
    game = Game()
    game.run()
