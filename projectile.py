"""Projectile module for player attacks."""

import pygame
import math
import config


class Projectile:
    """Projectile fired by the player towards mouse position."""
    
    def __init__(self, x, y, target_x, target_y):
        """Initialize a projectile.
        
        Args:
            x: Starting x position
            y: Starting y position
            target_x: Target x position (mouse click)
            target_y: Target y position (mouse click)
        """
        self.x = x
        self.y = y
        self.size = config.PROJECTILE_SIZE
        self.speed = config.PROJECTILE_SPEED
        self.color = config.PROJECTILE_COLOR
        self.damage = config.PROJECTILE_DAMAGE
        
        # Calculate direction vector
        dx = target_x - x
        dy = target_y - y
        distance = math.sqrt(dx**2 + dy**2)
        
        # Normalize and apply speed
        if distance > 0:
            self.vel_x = (dx / distance) * self.speed
            self.vel_y = (dy / distance) * self.speed
        else:
            self.vel_x = 0
            self.vel_y = 0
    
    def update(self):
        """Update projectile position."""
        self.x += self.vel_x
        self.y += self.vel_y
    
    def is_off_screen(self, screen_width, screen_height):
        """Check if projectile is off screen.
        
        Args:
            screen_width: Width of the game screen
            screen_height: Height of the game screen
            
        Returns:
            bool: True if projectile is off screen
        """
        return (self.x < -self.size or self.x > screen_width + self.size or
                self.y < -self.size or self.y > screen_height + self.size)
    
    def get_rect(self):
        """Get the projectile's rectangle for collision detection.
        
        Returns:
            pygame.Rect: Rectangle representing projectile's position and size
        """
        return pygame.Rect(self.x, self.y, self.size, self.size)
    
    def draw(self, screen):
        """Draw the projectile on the screen.
        
        Args:
            screen: pygame surface to draw on
        """
        pygame.draw.circle(screen, self.color, (int(self.x), int(self.y)), self.size // 2)
