# GPT Game - 2D Top-Down Shooter

A modular 2D top-down shooter game built with Pygame.

## Features

- **WASD Movement**: Control your character with keyboard
- **Mouse Click Attacks**: Shoot projectiles by clicking
- **Enemy AI**: Enemies spawn randomly and move around the map
- **Health System**: Both player and enemies have health bars
- **Score Tracking**: Earn points by defeating enemies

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
- **Left Mouse Click**: Shoot projectiles towards cursor
- **R**: Restart game (when game over)

### Objective
Survive as long as possible and defeat enemies to earn points. Avoid enemy contact as it damages your health!

## Project Structure

The game is built with a modular architecture for easy expansion:

- `main.py` - Main game loop and game state management
- `player.py` - Player class with movement and health
- `enemy.py` - Enemy class with AI and spawning logic
- `projectile.py` - Projectile class for attacks
- `config.py` - Game configuration and constants
- `requirements.txt` - Python dependencies

## Extending the Game

The modular structure makes it easy to add new features:
- Add new enemy types by extending the `Enemy` class
- Implement power-ups by creating a new module
- Add different weapons by extending the `Projectile` class
- Customize game balance by modifying values in `config.py`