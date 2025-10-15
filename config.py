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

# Enemy type settings
# Normal Enemy (default)
NORMAL_ENEMY_SPEED = 2
NORMAL_ENEMY_HEALTH = 30
NORMAL_ENEMY_COLOR = RED
NORMAL_ENEMY_SIZE = 25

# Fast Enemy
FAST_ENEMY_SPEED = 4
FAST_ENEMY_HEALTH = 15
FAST_ENEMY_COLOR = (255, 128, 0)  # Orange
FAST_ENEMY_SIZE = 20

# Tank Enemy
TANK_ENEMY_SPEED = 1
TANK_ENEMY_HEALTH = 60
TANK_ENEMY_COLOR = (139, 0, 0)  # Dark Red
TANK_ENEMY_SIZE = 35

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

# Weapon settings
# Sword (melee weapon)
SWORD_RANGE = 50
SWORD_DAMAGE = 25
SWORD_COOLDOWN_MS = 300  # milliseconds between swings
SWORD_COLOR = (192, 192, 192)  # Silver
SWORD_ARC_ANGLE = 90  # degrees

# Sprite settings (optional - set to None to use colored rectangles)
PLAYER_SPRITE = None  # Path to player sprite image
ENEMY_SPRITE = None  # Path to enemy sprite image
SWORD_SPRITE = None  # Path to sword sprite image
PROJECTILE_SPRITE = None  # Path to projectile sprite image
