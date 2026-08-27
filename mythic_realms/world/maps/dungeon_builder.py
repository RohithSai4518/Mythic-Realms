"""
Mythic Realms - Procedural Dungeon Room & Hallway Builder
=========================================================
Bsp (Binary Space Partitioning) and Cellular Automata dungeon generation algorithms.
"""

from dataclasses import dataclass, field
import random
from typing import List, Optional, Tuple

from mythic_realms.math_2d.rect import Rect
from mythic_realms.math_2d.vector2 import Vector2


@dataclass
class DungeonRoom:
    rect: Rect
    room_id: int
    is_boss_room: bool = False
    connected_rooms: List["DungeonRoom"] = field(default_factory=list)

    @property
    def center(self) -> Vector2:
        return Vector2(self.rect.center_x, self.rect.center_y)


class ProceduralDungeonBuilder:
    def __init__(self, width: int = 60, height: int = 60, min_room_size: int = 6, max_room_size: int = 14):
        self.width = width
        self.height = height
        self.min_room_size = min_room_size
        self.max_room_size = max_room_size
        self.rooms: List[DungeonRoom] = []
        self.grid: List[List[int]] = [[1 for _ in range(width)] for _ in range(height)] # 1 = Wall, 0 = Floor

    def generate(self, max_rooms: int = 12) -> List[DungeonRoom]:
        self.rooms.clear()
        self.grid = [[1 for _ in range(self.width)] for _ in range(self.height)]

        for i in range(max_rooms * 3):
            if len(self.rooms) >= max_rooms:
                break

            rw = random.randint(self.min_room_size, self.max_room_size)
            rh = random.randint(self.min_room_size, self.max_room_size)
            rx = random.randint(2, self.width - rw - 2)
            ry = random.randint(2, self.height - rh - 2)
            new_rect = Rect(rx, ry, rw, rh)

            # Check overlap
            if any(new_rect.intersects(r.rect) for r in self.rooms):
                continue

            room = DungeonRoom(new_rect, len(self.rooms))
            if len(self.rooms) == max_rooms - 1:
                room.is_boss_room = True

            # Carve room floors
            for y in range(ry, ry + rh):
                for x in range(rx, rx + rw):
                    self.grid[y][x] = 0

            # Connect with corridor to previous room
            if self.rooms:
                prev_center = self.rooms[-1].center
                cur_center = room.center
                self._carve_corridor(int(prev_center.x), int(prev_center.y), int(cur_center.x), int(cur_center.y))

            self.rooms.append(room)

        return self.rooms

    def _carve_corridor(self, x1: int, y1: int, x2: int, y2: int) -> None:
        # L-shaped corridor
        for x in range(min(x1, x2), max(x1, x2) + 1):
            if 0 <= x < self.width and 0 <= y1 < self.height:
                self.grid[y1][x] = 0
        for y in range(min(y1, y2), max(y1, y2) + 1):
            if 0 <= x2 < self.width and 0 <= y < self.height:
                self.grid[y][x2] = 0
