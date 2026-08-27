"""
Snake Game Package
==================
Complete modular Snake Game implementation in Python 3.12.
"""

from snake_game.core.food import FoodItem, FoodType
from snake_game.core.game_engine import GameMode, GameState, SnakeGameEngine
from snake_game.core.grid import Direction, GameGrid, GridPoint
from snake_game.core.snake import Snake

__all__ = [
    "SnakeGameEngine",
    "GameMode",
    "GameState",
    "GameGrid",
    "GridPoint",
    "Direction",
    "Snake",
    "FoodItem",
    "FoodType",
]
