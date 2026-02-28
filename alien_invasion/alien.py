import pygame
import os

from pygame.sprite import Sprite

class Alien(Sprite):
    """A class to represent a single alien in the fleet."""

    def __init__(self, ai_game):
        """Initialize the alien and set its starting position."""
        super().__init__()
        self.screen = ai_game.screen
        self.settings = ai_game.settings

        # Load the alien image and set its rect attribute.
        # Note: We need a valid image path. Assuming 'images/alien.bmp' exists or similar.
        # If not, we might need a placeholder or the user to provide one.
        # I'll use a try-except or just assume standard path for now.
        try:
            image_path = os.path.join(os.path.dirname(__file__), 'images/alien.bmp')
            self.image = pygame.image.load(image_path)
        except FileNotFoundError:
            # Fallback to a simple surface if image is missing to prevent crash during testing
            self.image = pygame.Surface((60, 60))
            self.image.fill((0, 255, 0))

        self.rect = self.image.get_rect()

        # Start each new alien near the top left of the screen.
        self.rect.x = self.rect.width
        self.rect.y = self.rect.height

        # Store the alien's exact horizontal position.
        self.x = float(self.rect.x)

    def check_edges(self):
        """Return True if alien is at edge of screen."""
        screen_rect = self.screen.get_rect()
        return (self.rect.right >= screen_rect.right) or (self.rect.left <= 0)

    def update(self):
        """Move the alien right or left."""
        self.x += (self.settings.alien_speed * 
                   self.settings.fleet_direction)
        self.rect.x = self.x
