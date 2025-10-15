"""Enemy module for the game."""

import pygame
import random
import math
import config


class Enemy:
    """Base enemy class that spawns randomly and moves around the map."""
    
    def __init__(self, x, y, size, speed, color, health, max_health):
        """Initialize an enemy.
        
        Args:
            x: Initial x position
            y: Initial y position
            size: Enemy size
            speed: Enemy movement speed
            color: Enemy color
            health: Current health
            max_health: Maximum health
        """
        self.x = x
        self.y = y
        self.size = size
        self.speed = speed
        self.color = color
        self.health = health
        self.max_health = max_health
        self.sprite = None  # Can be set to a pygame.Surface for sprite rendering
        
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
        if self.sprite:
            # Draw sprite if available
            sprite_rect = self.sprite.get_rect(topleft=(int(self.x), int(self.y)))
            screen.blit(self.sprite, sprite_rect)
        else:
            # Draw colored rectangle
            pygame.draw.rect(screen, self.color, (int(self.x), int(self.y), self.size, self.size))
        
        # Draw small health indicator
        bar_width = self.size
        bar_height = 3
        bar_x = int(self.x)
        bar_y = int(self.y) - 6
        
        health_ratio = self.health / self.max_health
        health_width = int(bar_width * health_ratio)
        
        pygame.draw.rect(screen, config.GREEN, (bar_x, bar_y, health_width, bar_height))


class NormalEnemy(Enemy):
    """Normal enemy with balanced stats."""
    
    def __init__(self, x, y):
        """Initialize a normal enemy.
        
        Args:
            x: Initial x position
            y: Initial y position
        """
        super().__init__(
            x, y,
            config.NORMAL_ENEMY_SIZE,
            config.NORMAL_ENEMY_SPEED,
            config.NORMAL_ENEMY_COLOR,
            config.NORMAL_ENEMY_HEALTH,
            config.NORMAL_ENEMY_HEALTH
        )


class FastEnemy(Enemy):
    """Fast enemy with low health."""
    
    def __init__(self, x, y):
        """Initialize a fast enemy.
        
        Args:
            x: Initial x position
            y: Initial y position
        """
        super().__init__(
            x, y,
            config.FAST_ENEMY_SIZE,
            config.FAST_ENEMY_SPEED,
            config.FAST_ENEMY_COLOR,
            config.FAST_ENEMY_HEALTH,
            config.FAST_ENEMY_HEALTH
        )


class TankEnemy(Enemy):
    """Tank enemy with high health but slow speed."""
    
    def __init__(self, x, y):
        """Initialize a tank enemy.
        
        Args:
            x: Initial x position
            y: Initial y position
        """
        super().__init__(
            x, y,
            config.TANK_ENEMY_SIZE,
            config.TANK_ENEMY_SPEED,
            config.TANK_ENEMY_COLOR,
            config.TANK_ENEMY_HEALTH,
            config.TANK_ENEMY_HEALTH
        )


def spawn_enemy(screen_width, screen_height, player, min_distance=150):
    """Spawn a new enemy at a random position away from player.
    
    Args:
        screen_width: Width of the game screen
        screen_height: Height of the game screen
        player: Player object to avoid spawning too close
        min_distance: Minimum distance from player
        
    Returns:
        Enemy: New enemy instance (randomly chosen type)
    """
    # Choose enemy type randomly
    enemy_types = [NormalEnemy, FastEnemy, TankEnemy]
    weights = [0.5, 0.3, 0.2]  # 50% normal, 30% fast, 20% tank
    enemy_class = random.choices(enemy_types, weights=weights)[0]
    
    # Find valid spawn position
    max_size = max(config.NORMAL_ENEMY_SIZE, config.FAST_ENEMY_SIZE, config.TANK_ENEMY_SIZE)
    while True:
        x = random.randint(0, screen_width - max_size)
        y = random.randint(0, screen_height - max_size)
        
        # Check distance from player
        dx = x - player.x
        dy = y - player.y
        distance = math.sqrt(dx**2 + dy**2)
        
        if distance >= min_distance:
            return enemy_class(x, y)
