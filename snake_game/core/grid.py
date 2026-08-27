"""
Snake Game - Grid Coordinates & Geometry
========================================
2D grid spatial representation, point arithmetic, and bounds wrapping.
"""

from dataclasses import dataclass
from typing import Iterator, List, Optional, Set, Tuple


@dataclass(frozen=True)
class GridPoint:
    x: int
    y: int

    def __add__(self, other: "GridPoint") -> "GridPoint":
        return GridPoint(self.x + other.x, self.y + other.y)

    def __sub__(self, other: "GridPoint") -> "GridPoint":
        return GridPoint(self.x - other.x, self.y - other.y)

    def manhattan_distance(self, other: "GridPoint") -> int:
        return abs(self.x - other.x) + abs(self.y - other.y)


class Direction:
    UP = GridPoint(0, -1)
    DOWN = GridPoint(0, 1)
    LEFT = GridPoint(-1, 0)
    RIGHT = GridPoint(1, 0)
    NONE = GridPoint(0, 0)

    @classmethod
    def is_opposite(cls, d1: GridPoint, d2: GridPoint) -> bool:
        return (d1.x + d2.x == 0 and d1.y + d2.y == 0) and (d1 != cls.NONE and d2 != cls.NONE)

    @classmethod
    def from_str(cls, s: str) -> GridPoint:
        s = s.upper().strip()
        if s in ("UP", "W", "ARROWUP"):
            return cls.UP
        elif s in ("DOWN", "S", "ARROWDOWN"):
            return cls.DOWN
        elif s in ("LEFT", "A", "ARROWLEFT"):
            return cls.LEFT
        elif s in ("RIGHT", "D", "ARROWRIGHT"):
            return cls.RIGHT
        return cls.NONE


class GameGrid:
    def __init__(self, width: int = 30, height: int = 20, wrap_walls: bool = False):
        self.width = width
        self.height = height
        self.wrap_walls = wrap_walls

    def is_in_bounds(self, p: GridPoint) -> bool:
        return 0 <= p.x < self.width and 0 <= p.y < self.height

    def wrap_point(self, p: GridPoint) -> GridPoint:
        if self.wrap_walls:
            return GridPoint(p.x % self.width, p.y % self.height)
        return p

    def get_all_cells(self) -> Set[GridPoint]:
        cells = set()
        for y in range(self.height):
            for x in range(self.width):
                cells.add(GridPoint(x, y))
        return cells
