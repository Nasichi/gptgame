# GPT Game - AI Coding Instructions

## Project Overview
A modular 2D top-down shooter built with Pygame. The architecture follows a clear entity-component pattern with centralized configuration and clean separation of concerns.

## Architecture Patterns

### Configuration-First Design
- All game constants live in `config.py` - always reference these instead of hardcoding values
- Colors, sizes, speeds, and gameplay parameters are centralized
- Example: `config.PLAYER_SPEED`, `config.ENEMY_SPAWN_RATE`, `config.PROJECTILE_DAMAGE`

### Entity System
Each game object follows the same pattern:
- `__init__()` for setup with position parameters
- `update()` for logic (takes screen bounds and relevant objects)
- `get_rect()` for collision detection (returns `pygame.Rect`)
- `draw()` for rendering (takes screen surface)
- `is_alive()` and `take_damage()` for health management

### Game Loop Structure (main.py)
The `Game` class manages state through three phases:
1. **Event Handling**: Mouse clicks create projectiles, keyboard input handled in update
2. **Update**: Entity updates, collision detection, spawning logic
3. **Draw**: Rendering entities and UI, game over screen

### Collision System
- All entities use `pygame.Rect` collision detection via `get_rect()`
- Projectiles check against enemies and remove themselves on hit
- Player collision with enemies triggers damage cooldown system
- Example pattern: `if rect1.colliderect(rect2):`

### Spawning and Management
- Enemies spawn via `spawn_enemy()` function in `enemy.py` (outside player vicinity)
- Lists are modified during iteration using `for item in items[:]` pattern
- Timer-based spawning: `enemy_spawn_timer >= config.ENEMY_SPAWN_RATE`

## Development Workflow

### Running the Game
```bash
python main.py
```

### Dependencies
Single dependency managed via `requirements.txt`:
```bash
pip install -r requirements.txt
```

## Key Implementation Details

### Movement System
- Player: WASD keys with boundary checking in `player.move()`
- Enemies: Vector-based movement with wall bouncing and occasional player targeting
- Projectiles: Calculated velocity from start to target position using math normalization

### Health and Damage
- Player has damage cooldown (`config.PLAYER_DAMAGE_COOLDOWN_FRAMES`) to prevent instant death
- Health bars rendered above entities using proportional green/red rectangles
- Death check: `not entity.is_alive()` returns `health <= 0`

### UI Rendering
- Text rendered with `pygame.font.Font` objects stored in Game class
- UI elements positioned absolutely (score top-left, instructions bottom-left)
- Game over screen centers text using `get_rect(center=position)`

## Adding New Features
- Extend entity classes for new game objects (follow the entity pattern above)
- Add configuration constants to `config.py` first
- Implement collision detection via `get_rect()` method
- Update the main game loop's update/draw cycles as needed