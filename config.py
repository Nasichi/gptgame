"""Game configuration constants."""

# Screen settings
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors (R, G, B)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 100, 255)
YELLOW = (255, 255, 0)
GRAY = (128, 128, 128)

# Player settings
PLAYER_SIZE = 30
PLAYER_SPEED = 5
PLAYER_COLOR = BLUE
PLAYER_MAX_HEALTH = 100

# Enemy settings
ENEMY_SIZE = 25
ENEMY_SPEED = 2
ENEMY_COLOR = RED
ENEMY_SPAWN_RATE = 2000  # milliseconds between spawns
ENEMY_MAX_COUNT = 10
ENEMY_HEALTH = 30

# Projectile settings
PROJECTILE_SIZE = 8
PROJECTILE_SPEED = 10
PROJECTILE_COLOR = YELLOW
PROJECTILE_DAMAGE = 10

# Game settings
SCORE_PER_KILL = 10
PLAYER_DAMAGE_COOLDOWN_FRAMES = 30  # 0.5 seconds at 60 FPS

# Shooting settings
# Cooldown between shots when holding down the mouse button (in milliseconds)
PLAYER_SHOOT_COOLDOWN_MS = 150
