"""Main game module - 2D top-down game with pygame."""

import pygame
import sys
import config
from player import Player
from enemy import spawn_enemy
from projectile import Projectile
from weapon import Gun, Sword


class Game:
    """Main game class that manages the game loop and state."""

    def __init__(self):
        """Initialize the game."""
        pygame.init()

        # Create screen
        self.screen = pygame.display.set_mode((config.SCREEN_WIDTH, config.SCREEN_HEIGHT))
        pygame.display.set_caption("2D Top-Down Game")

        # Clock for FPS
        self.clock = pygame.time.Clock()

        # Game state
        self.running = True
        self.game_over = False
        self.score = 0

        # Create player in center
        self.player = Player(
            config.SCREEN_WIDTH // 2 - config.PLAYER_SIZE // 2,
            config.SCREEN_HEIGHT // 2 - config.PLAYER_SIZE // 2,
        )

        # Game objects
        self.enemies = []
        self.projectiles = []
        self.sword_swings = []  # Active sword swings

        # Enemy spawning
        self.enemy_spawn_timer = 0

        # Font for UI
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)

        # Weapons
        self.gun = Gun()
        self.sword = Sword()
        self.current_weapon = self.gun  # Start with gun
        self.player.weapon = self.current_weapon

        # Shooting state
        self.shooting = False
        self.shoot_cooldown_timer = 0  # milliseconds since last shot

    def handle_events(self):
        """Handle pygame events."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False

            # Mouse click/hold to attack
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if not self.game_over:
                    self.shooting = True
                    # Attack immediately on press
                    self.fire_weapon()
            elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
                self.shooting = False

            # Restart on game over
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                if self.game_over:
                    self.reset_game()
            
            # Weapon switching
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_1:
                if not self.game_over:
                    self.current_weapon = self.gun
                    self.player.weapon = self.current_weapon
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_2:
                if not self.game_over:
                    self.current_weapon = self.sword
                    self.player.weapon = self.current_weapon

    def update(self):
        """Update game state."""
        if self.game_over:
            return

        # Delta time in milliseconds since last frame
        dt_ms = self.clock.get_time()

        # Get keyboard state
        keys = pygame.key.get_pressed()

        # Update player
        self.player.move(keys, config.SCREEN_WIDTH, config.SCREEN_HEIGHT)
        
        # Update weapons
        self.gun.update(dt_ms)
        self.sword.update(dt_ms)

        # Spawn enemies
        self.enemy_spawn_timer += dt_ms
        if (
            self.enemy_spawn_timer >= config.ENEMY_SPAWN_RATE
            and len(self.enemies) < config.ENEMY_MAX_COUNT
        ):
            self.enemies.append(
                spawn_enemy(config.SCREEN_WIDTH, config.SCREEN_HEIGHT, self.player)
            )
            self.enemy_spawn_timer = 0

        # Update enemies
        for enemy in self.enemies[:]:
            enemy.update(config.SCREEN_WIDTH, config.SCREEN_HEIGHT, self.player)

            # Check collision with player
            if enemy.get_rect().colliderect(self.player.get_rect()):
                self.player.take_damage(5)  # 5 damage per hit (with cooldown)

        # Update projectiles
        for projectile in self.projectiles[:]:
            projectile.update()

            # Remove if off screen
            if projectile.is_off_screen(config.SCREEN_WIDTH, config.SCREEN_HEIGHT):
                self.projectiles.remove(projectile)
                continue

            # Check collision with enemies
            for enemy in self.enemies[:]:
                if projectile.get_rect().colliderect(enemy.get_rect()):
                    enemy.take_damage(projectile.damage)
                    if projectile in self.projectiles:
                        self.projectiles.remove(projectile)

                    # Remove dead enemies
                    if not enemy.is_alive():
                        self.enemies.remove(enemy)
                        self.score += config.SCORE_PER_KILL
                    break
        
        # Update sword swings
        for swing in self.sword_swings[:]:
            swing.update(dt_ms)
            
            # Remove if no longer active
            if not swing.is_active():
                self.sword_swings.remove(swing)
                continue
            
            # Check collision with enemies
            for enemy in self.enemies[:]:
                enemy_id = id(enemy)
                if enemy_id not in swing.hit_enemies and swing.check_hit(enemy.get_rect()):
                    enemy.take_damage(swing.damage)
                    swing.hit_enemies.add(enemy_id)
                    
                    # Remove dead enemies
                    if not enemy.is_alive():
                        self.enemies.remove(enemy)
                        self.score += config.SCORE_PER_KILL

        # Check if player is dead
        if not self.player.is_alive():
            self.game_over = True
            self.shooting = False

        # Handle auto-fire when holding mouse button
        if self.shooting and not self.game_over:
            self.fire_weapon()

    def draw(self):
        """Draw everything on screen."""
        # Clear screen
        self.screen.fill(config.BLACK)

        if not self.game_over:
            # Draw player
            self.player.draw(self.screen)

            # Draw enemies
            for enemy in self.enemies:
                enemy.draw(self.screen)

            # Draw projectiles
            for projectile in self.projectiles:
                projectile.draw(self.screen)
            
            # Note: Sword swings are drawn as part of the player weapon in player.draw()

            # Draw UI
            self.draw_ui()
        else:
            # Draw game over screen
            self.draw_game_over()

        # Update display
        pygame.display.flip()

    def draw_ui(self):
        """Draw UI elements (score, health, instructions)."""
        # Score
        score_text = self.font.render(f"Score: {self.score}", True, config.WHITE)
        self.screen.blit(score_text, (10, 10))

        # Health
        health_text = self.small_font.render(
            f"Health: {self.player.health}/{self.player.max_health}", True, config.WHITE
        )
        self.screen.blit(health_text, (10, 50))

        # Enemy count
        enemy_text = self.small_font.render(
            f"Enemies: {len(self.enemies)}", True, config.WHITE
        )
        self.screen.blit(enemy_text, (10, 75))

        # Current weapon
        weapon_name = "Gun" if isinstance(self.current_weapon, Gun) else "Sword"
        weapon_text = self.small_font.render(f"Weapon: {weapon_name}", True, config.WHITE)
        self.screen.blit(weapon_text, (10, 100))
        
        # Instructions
        instructions = [
            "WASD - Move",
            "Mouse Click - Attack",
            "1 - Gun  2 - Sword",
        ]
        y_offset = config.SCREEN_HEIGHT - 85
        for instruction in instructions:
            text = self.small_font.render(instruction, True, config.GRAY)
            self.screen.blit(text, (10, y_offset))
            y_offset += 25

    def draw_game_over(self):
        """Draw game over screen."""
        # Game Over text
        game_over_text = self.font.render("GAME OVER", True, config.RED)
        text_rect = game_over_text.get_rect(
            center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2 - 50)
        )
        self.screen.blit(game_over_text, text_rect)

        # Final score
        score_text = self.font.render(f"Final Score: {self.score}", True, config.WHITE)
        score_rect = score_text.get_rect(
            center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2)
        )
        self.screen.blit(score_text, score_rect)

        # Restart instruction
        restart_text = self.small_font.render("Press R to Restart", True, config.GREEN)
        restart_rect = restart_text.get_rect(
            center=(config.SCREEN_WIDTH // 2, config.SCREEN_HEIGHT // 2 + 50)
        )
        self.screen.blit(restart_text, restart_rect)

    def reset_game(self):
        """Reset the game to initial state."""
        self.game_over = False
        self.score = 0

        self.player = Player(
            config.SCREEN_WIDTH // 2 - config.PLAYER_SIZE // 2,
            config.SCREEN_HEIGHT // 2 - config.PLAYER_SIZE // 2,
        )
        
        # Reset weapons
        self.gun = Gun()
        self.sword = Sword()
        self.current_weapon = self.gun
        self.player.weapon = self.current_weapon

        self.enemies = []
        self.projectiles = []
        self.sword_swings = []
        self.enemy_spawn_timer = 0
        self.shooting = False
        self.shoot_cooldown_timer = 0

    def run(self):
        """Main game loop."""
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(config.FPS)

        pygame.quit()
        sys.exit()

    def fire_weapon(self):
        """Helper method to use current weapon towards mouse."""
        mouse_x, mouse_y = pygame.mouse.get_pos()
        player_center_x = self.player.x + self.player.size // 2
        player_center_y = self.player.y + self.player.size // 2
        
        result = self.current_weapon.attack(player_center_x, player_center_y, mouse_x, mouse_y)
        
        if result:
            if isinstance(result, Projectile):
                self.projectiles.append(result)
            else:  # SwordSwing
                self.sword_swings.append(result)


def main():
    """Entry point for the game."""
    game = Game()
    game.run()


if __name__ == "__main__":
    main()
