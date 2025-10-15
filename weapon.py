"""Weapon module for player attacks."""

import pygame
import math
import config


class Weapon:
    """Base weapon class."""
    
    def __init__(self):
        """Initialize the weapon."""
        self.cooldown_timer = 0
        self.cooldown_ms = 0
        
    def update(self, dt_ms):
        """Update weapon state (cooldown, etc).
        
        Args:
            dt_ms: Delta time in milliseconds
        """
        if self.cooldown_timer > 0:
            self.cooldown_timer -= dt_ms
            if self.cooldown_timer < 0:
                self.cooldown_timer = 0
    
    def can_attack(self):
        """Check if weapon can attack.
        
        Returns:
            bool: True if cooldown is ready
        """
        return self.cooldown_timer <= 0
    
    def attack(self, player_x, player_y, target_x, target_y):
        """Execute weapon attack.
        
        Args:
            player_x: Player x position
            player_y: Player y position
            target_x: Target x position (e.g., mouse x)
            target_y: Target y position (e.g., mouse y)
            
        Returns:
            Object created by attack (projectile, effect, etc) or None
        """
        raise NotImplementedError("Subclasses must implement attack()")
    
    def draw(self, screen, player_x, player_y):
        """Draw weapon visual (if any).
        
        Args:
            screen: pygame surface to draw on
            player_x: Player x position
            player_y: Player y position
        """
        pass


class Gun(Weapon):
    """Gun weapon that fires projectiles."""
    
    def __init__(self):
        """Initialize the gun."""
        super().__init__()
        self.cooldown_ms = config.PLAYER_SHOOT_COOLDOWN_MS
        
    def attack(self, player_x, player_y, target_x, target_y):
        """Fire a projectile towards target.
        
        Args:
            player_x: Player center x position
            player_y: Player center y position
            target_x: Target x position (mouse)
            target_y: Target y position (mouse)
            
        Returns:
            Projectile: New projectile instance
        """
        from projectile import Projectile
        
        if not self.can_attack():
            return None
            
        self.cooldown_timer = self.cooldown_ms
        return Projectile(player_x, player_y, target_x, target_y)


class Sword(Weapon):
    """Sword weapon for melee attacks."""
    
    def __init__(self):
        """Initialize the sword."""
        super().__init__()
        self.cooldown_ms = config.SWORD_COOLDOWN_MS
        self.range = config.SWORD_RANGE
        self.damage = config.SWORD_DAMAGE
        self.swing_timer = 0
        self.swing_duration = 150  # milliseconds
        self.swing_angle = 0
        
    def update(self, dt_ms):
        """Update sword state including swing animation.
        
        Args:
            dt_ms: Delta time in milliseconds
        """
        super().update(dt_ms)
        
        if self.swing_timer > 0:
            self.swing_timer -= dt_ms
            if self.swing_timer < 0:
                self.swing_timer = 0
    
    def attack(self, player_x, player_y, target_x, target_y):
        """Execute a sword swing towards target.
        
        Args:
            player_x: Player center x position
            player_y: Player center y position
            target_x: Target x position (mouse)
            target_y: Target y position (mouse)
            
        Returns:
            SwordSwing: New sword swing effect
        """
        if not self.can_attack():
            return None
            
        self.cooldown_timer = self.cooldown_ms
        self.swing_timer = self.swing_duration
        
        # Calculate angle to target
        dx = target_x - player_x
        dy = target_y - player_y
        self.swing_angle = math.atan2(dy, dx)
        
        return SwordSwing(player_x, player_y, self.swing_angle, self.range, self.damage, self.swing_duration)
    
    def draw(self, screen, player_x, player_y):
        """Draw sword during swing animation.
        
        Args:
            screen: pygame surface to draw on
            player_x: Player center x position
            player_y: Player center y position
        """
        if self.swing_timer > 0:
            # Calculate sword tip position
            progress = 1 - (self.swing_timer / self.swing_duration)
            angle_offset = (progress - 0.5) * math.radians(config.SWORD_ARC_ANGLE)
            current_angle = self.swing_angle + angle_offset
            
            end_x = player_x + math.cos(current_angle) * self.range
            end_y = player_y + math.sin(current_angle) * self.range
            
            pygame.draw.line(screen, config.SWORD_COLOR, 
                           (int(player_x), int(player_y)), 
                           (int(end_x), int(end_y)), 4)


class SwordSwing:
    """Represents a sword swing attack effect."""
    
    def __init__(self, x, y, angle, range_val, damage, duration_ms):
        """Initialize a sword swing.
        
        Args:
            x: Origin x position
            y: Origin y position
            angle: Angle of the swing (radians)
            range_val: Range of the swing
            damage: Damage dealt
            duration_ms: Duration of the swing in milliseconds
        """
        self.x = x
        self.y = y
        self.angle = angle
        self.range = range_val
        self.damage = damage
        self.duration_ms = duration_ms
        self.timer = duration_ms
        self.arc_angle = math.radians(config.SWORD_ARC_ANGLE)
        self.hit_enemies = set()  # Track enemies already hit
        
    def update(self, dt_ms):
        """Update swing timer.
        
        Args:
            dt_ms: Delta time in milliseconds
        """
        self.timer -= dt_ms
        
    def is_active(self):
        """Check if swing is still active.
        
        Returns:
            bool: True if swing is still happening
        """
        return self.timer > 0
    
    def check_hit(self, enemy_rect):
        """Check if the swing hits an enemy.
        
        Args:
            enemy_rect: pygame.Rect of the enemy
            
        Returns:
            bool: True if enemy is within swing arc
        """
        # Get enemy center
        enemy_x = enemy_rect.centerx
        enemy_y = enemy_rect.centery
        
        # Check distance
        dx = enemy_x - self.x
        dy = enemy_y - self.y
        distance = math.sqrt(dx**2 + dy**2)
        
        if distance > self.range:
            return False
        
        # Check angle (is enemy within swing arc)
        enemy_angle = math.atan2(dy, dx)
        angle_diff = abs(enemy_angle - self.angle)
        
        # Normalize angle difference to [-pi, pi]
        while angle_diff > math.pi:
            angle_diff -= 2 * math.pi
        while angle_diff < -math.pi:
            angle_diff += 2 * math.pi
        
        return abs(angle_diff) <= self.arc_angle / 2
