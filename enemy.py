"""Enemy module for the game."""

import pygame
import random
import math
import config


class Enemy:
    """Enemy that spawns randomly and moves around the map."""
    
    def __init__(self, x, y):
        """Initialize an enemy.
        
        Args:
            x: Initial x position
            y: Initial y position
        """
        self.x = x
        self.y = y
        self.size = config.ENEMY_SIZE
        self.speed = config.ENEMY_SPEED
        self.color = config.ENEMY_COLOR
        self.health = config.ENEMY_HEALTH
        
        # Random movement direction
        angle = random.uniform(0, 2 * math.pi)
        self.vel_x = math.cos(angle) * self.speed
        self.vel_y = math.sin(angle) * self.speed
        
        # Timer for changing direction
        self.direction_change_timer = 0
        self.direction_change_interval = random.randint(60, 180)  # frames
    
    def update(self, screen_width, screen_height, player):
        """Update enemy position and behavior.
        
        Args:
            screen_width: Width of the game screen
            screen_height: Height of the game screen
            player: Player object to chase
        """
        # Occasionally move towards player
        if random.random() < 0.02:  # 2% chance per frame to start chasing
            dx = player.x - self.x
            dy = player.y - self.y
            distance = math.sqrt(dx**2 + dy**2)
            
            if distance > 0:
                self.vel_x = (dx / distance) * self.speed
                self.vel_y = (dy / distance) * self.speed
        
        # Random direction change
        self.direction_change_timer += 1
        if self.direction_change_timer >= self.direction_change_interval:
            angle = random.uniform(0, 2 * math.pi)
            self.vel_x = math.cos(angle) * self.speed
            self.vel_y = math.sin(angle) * self.speed
            self.direction_change_timer = 0
            self.direction_change_interval = random.randint(60, 180)
        
        # Move
        self.x += self.vel_x
        self.y += self.vel_y
        
        # Bounce off walls
        if self.x <= 0 or self.x >= screen_width - self.size:
            self.vel_x *= -1
            self.x = max(0, min(self.x, screen_width - self.size))
        
        if self.y <= 0 or self.y >= screen_height - self.size:
            self.vel_y *= -1
            self.y = max(0, min(self.y, screen_height - self.size))
    
    def get_rect(self):
        """Get the enemy's rectangle for collision detection.
        
        Returns:
            pygame.Rect: Rectangle representing enemy's position and size
        """
        return pygame.Rect(self.x, self.y, self.size, self.size)
    
    def take_damage(self, amount):
        """Reduce enemy health.
        
        Args:
            amount: Damage amount to subtract from health
        """
        self.health -= amount
        if self.health < 0:
            self.health = 0
    
    def is_alive(self):
        """Check if enemy is still alive.
        
        Returns:
            bool: True if health > 0, False otherwise
        """
        return self.health > 0
    
    def draw(self, screen):
        """Draw the enemy on the screen.
        
        Args:
            screen: pygame surface to draw on
        """
        pygame.draw.rect(screen, self.color, (int(self.x), int(self.y), self.size, self.size))
        
        # Draw small health indicator
        bar_width = self.size
        bar_height = 3
        bar_x = int(self.x)
        bar_y = int(self.y) - 6
        
        health_ratio = self.health / config.ENEMY_HEALTH
        health_width = int(bar_width * health_ratio)
        
        pygame.draw.rect(screen, config.GREEN, (bar_x, bar_y, health_width, bar_height))


def spawn_enemy(screen_width, screen_height, player, min_distance=150):
    """Spawn a new enemy at a random position away from player.
    
    Args:
        screen_width: Width of the game screen
        screen_height: Height of the game screen
        player: Player object to avoid spawning too close
        min_distance: Minimum distance from player
        
    Returns:
        Enemy: New enemy instance
    """
    while True:
        x = random.randint(0, screen_width - config.ENEMY_SIZE)
        y = random.randint(0, screen_height - config.ENEMY_SIZE)
        
        # Check distance from player
        dx = x - player.x
        dy = y - player.y
        distance = math.sqrt(dx**2 + dy**2)
        
        if distance >= min_distance:
            return Enemy(x, y)
