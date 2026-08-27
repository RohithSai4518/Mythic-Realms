"""
Snake Game - Obstacles & Maze Campaign Maps
===========================================
Pre-configured obstacle layouts for Campaign and Maze modes.
"""

from typing import List, Set

from snake_game.core.grid import GameGrid, GridPoint


class ObstacleMap:
    def __init__(self, name: str, obstacles: Set[GridPoint]):
        self.name = name
        self.obstacles = obstacles


class MapTemplates:
    @staticmethod
    def get_classic_empty(width: int = 30, height: int = 20) -> ObstacleMap:
        return ObstacleMap("Open Arena", set())

    @staticmethod
    def get_four_corners(width: int = 30, height: int = 20) -> ObstacleMap:
        obs = set()
        # Corner blocks
        for x in range(3, 7):
            for y in range(3, 7):
                obs.add(GridPoint(x, y))
                obs.add(GridPoint(width - 1 - x, y))
                obs.add(GridPoint(x, height - 1 - y))
                obs.add(GridPoint(width - 1 - x, height - 1 - y))
        return ObstacleMap("Four Pillars", obs)

    @staticmethod
    def get_center_cross(width: int = 30, height: int = 20) -> ObstacleMap:
        obs = set()
        cx = width // 2
        cy = height // 2
        for x in range(cx - 5, cx + 6):
            if x != cx:
                obs.add(GridPoint(x, cy))
        for y in range(cy - 4, cy + 5):
            if y != cy:
                obs.add(GridPoint(cx, y))
        return ObstacleMap("Crossroads", obs)

    @staticmethod
    def get_labyrinth(width: int = 30, height: int = 20) -> ObstacleMap:
        obs = set()
        # Horizontal bars
        for x in range(4, width - 4):
            if x not in (10, 11, 19, 20):
                obs.add(GridPoint(x, 5))
                obs.add(GridPoint(x, height - 6))
        return ObstacleMap("The Labyrinth", obs)
