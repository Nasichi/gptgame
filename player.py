"""Player module for the game."""

import pygame
import config


class Player:
    """Player character with WASD movement."""
    
    def __init__(self, x, y):
        """Initialize the player.
        
        Args:
            x: Initial x position
            y: Initial y position
        """
        self.x = x
        self.y = y
        self.size = config.PLAYER_SIZE
        self.speed = config.PLAYER_SPEED
        self.color = config.PLAYER_COLOR
        self.health = config.PLAYER_MAX_HEALTH
        self.max_health = config.PLAYER_MAX_HEALTH
        self.damage_cooldown = 0  # Cooldown timer for taking damage
        
    def move(self, keys, screen_width, screen_height):
        """Move the player based on keyboard input.
        
        Args:
            keys: pygame key state
            screen_width: Width of the game screen
            screen_height: Height of the game screen
        """
        # WASD movement
        if keys[pygame.K_w] and self.y > 0:
            self.y -= self.speed
        if keys[pygame.K_s] and self.y < screen_height - self.size:
            self.y += self.speed
        if keys[pygame.K_a] and self.x > 0:
            self.x -= self.speed
        if keys[pygame.K_d] and self.x < screen_width - self.size:
            self.x += self.speed
        
        # Update damage cooldown
        if self.damage_cooldown > 0:
            self.damage_cooldown -= 1
    
    def get_rect(self):
        """Get the player's rectangle for collision detection.
        
        Returns:
            pygame.Rect: Rectangle representing player's position and size
        """
        return pygame.Rect(self.x, self.y, self.size, self.size)
    
    def take_damage(self, amount):
        """Reduce player health.
        
        Args:
            amount: Damage amount to subtract from health
        """
        if self.damage_cooldown <= 0:
            self.health -= amount
            if self.health < 0:
                self.health = 0
            self.damage_cooldown = 30  # 30 frames = 0.5 seconds at 60 FPS
    
    def is_alive(self):
        """Check if player is still alive.
        
        Returns:
            bool: True if health > 0, False otherwise
        """
        return self.health > 0
    
    def draw(self, screen):
        """Draw the player on the screen.
        
        Args:
            screen: pygame surface to draw on
        """
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.size, self.size))
        
        # Draw health bar above player
        bar_width = self.size
        bar_height = 5
        bar_x = self.x
        bar_y = self.y - 10
        
        # Background (red)
        pygame.draw.rect(screen, config.RED, (bar_x, bar_y, bar_width, bar_height))
        
        # Health (green)
        health_width = int(bar_width * (self.health / self.max_health))
        pygame.draw.rect(screen, config.GREEN, (bar_x, bar_y, health_width, bar_height))
