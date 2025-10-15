# GPT Game - 2D Top-Down Shooter

A modular 2D top-down shooter game built with Pygame.

## Features

- **WASD Movement**: Control your character with keyboard
- **Multiple Weapons**: Switch between Gun (ranged) and Sword (melee)
  - Gun: Fires projectiles at range
  - Sword: Powerful melee attacks in a wide arc
- **Enemy Variety**: Three distinct enemy types with different stats:
  - Normal Enemy: Balanced speed and health
  - Fast Enemy: Quick but fragile
  - Tank Enemy: Slow but very durable
- **Enemy AI**: Enemies spawn randomly and move around the map
- **Health System**: Both player and enemies have health bars
- **Score Tracking**: Earn points by defeating enemies
- **Sprite Support**: Extendable architecture for sprite-based graphics

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

## How to Play

Run the game:
```bash
python main.py
```

### Controls
- **W/A/S/D**: Move your character
- **Left Mouse Click**: Attack with current weapon
- **1**: Switch to Gun (ranged weapon)
- **2**: Switch to Sword (melee weapon)
- **R**: Restart game (when game over)

### Objective
Survive as long as possible and defeat enemies to earn points. Avoid enemy contact as it damages your health!

Use the Gun for safe ranged attacks, or switch to the Sword for powerful close-range damage. Each enemy type requires different strategies:
- Fast enemies are dangerous but die quickly
- Tank enemies need sustained damage to defeat
- Normal enemies provide balanced challenges

## Project Structure

The game is built with a modular architecture for easy expansion:

- `main.py` - Main game loop and game state management
- `player.py` - Player class with movement, health, and weapon support
- `enemy.py` - Enemy base class and type variants (Normal, Fast, Tank)
- `weapon.py` - Weapon system with Gun and Sword implementations
- `projectile.py` - Projectile class for ranged attacks
- `config.py` - Game configuration and constants
- `requirements.txt` - Python dependencies

## Extending the Game

The modular structure makes it easy to add new features:
- **Add new enemy types**: Extend the `Enemy` base class (see `NormalEnemy`, `FastEnemy`, `TankEnemy` examples)
- **Add new weapons**: Extend the `Weapon` base class and implement the `attack()` method
- **Add sprites**: Set the `sprite` attribute on Player/Enemy instances with a `pygame.Surface`
  - Configure sprite paths in `config.py` (`PLAYER_SPRITE`, `ENEMY_SPRITE`, etc.)
- **Implement power-ups**: Create a new module following the entity pattern
- **Customize game balance**: Modify values in `config.py` for all game parameters

### Adding Custom Sprites

To add sprite graphics:
1. Place your image files in the game directory
2. Update `config.py` with sprite paths:
   ```python
   PLAYER_SPRITE = "path/to/player.png"
   ENEMY_SPRITE = "path/to/enemy.png"
   ```
3. Load sprites in `main.py` using `pygame.image.load()`
4. Set the `sprite` attribute on your entities

The game will automatically use sprites if available, otherwise falls back to colored rectangles.