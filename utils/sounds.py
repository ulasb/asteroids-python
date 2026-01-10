import pygame
import os

class SoundManager:
    def __init__(self):
        pygame.mixer.init()
        self.sounds = {}
        # We'll use a directory for sounds
        self.sound_dir = "assets/sounds"
        if not os.path.exists(self.sound_dir):
            os.makedirs(self.sound_dir)

    def load_sound(self, name, filename):
        path = os.path.join(self.sound_dir, filename)
        if os.path.exists(path):
            self.sounds[name] = pygame.mixer.Sound(path)
        else:
            print(f"Warning: Sound file {path} not found.")

    def play(self, name):
        if name in self.sounds:
            self.sounds[name].play()

# Initialize global instance
_instance = None

def get_sound_manager():
    global _instance
    if _instance is None:
        _instance = SoundManager()
        # Define expected sounds
        _instance.load_sound("fire", "fire.wav")
        _instance.load_sound("explosion", "explosion.wav")
        _instance.load_sound("thrust", "thrust.wav")
        _instance.load_sound("saucer", "saucer.wav")
    return _instance
