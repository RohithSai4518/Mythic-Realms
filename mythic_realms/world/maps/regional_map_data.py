"""
Mythic Realms - Regional Map Matrix Definitions
================================================
Defines complete 50x50 tile grid collision, terrain layers, spawn coordinates,
and transitions across all 8 major kingdoms.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple

from mythic_realms.math_2d.vector2 import Vector2
from mythic_realms.world.environment import BiomeType
from mythic_realms.world.tile import Tile, TileType


@dataclass
class MapLayer:
    name: str
    width: int
    height: int
    data: List[List[int]] = field(default_factory=list)


@dataclass
class RegionalMapLayout:
    region_id: str
    region_name: str
    width: int
    height: int
    tile_size: int = 32
    spawn_point: Vector2 = field(default_factory=lambda: Vector2(400, 400))
    dungeon_entrances: List[Tuple[str, Vector2]] = field(default_factory=list)
    exit_portals: List[Tuple[str, Vector2, Vector2]] = field(default_factory=list) # (target_region, source_pos, target_pos)
    collision_matrix: List[List[bool]] = field(default_factory=list)

    def is_tile_walkable(self, tile_x: int, tile_y: int) -> bool:
        if 0 <= tile_x < self.width and 0 <= tile_y < self.height:
            if self.collision_matrix and len(self.collision_matrix) > tile_y:
                return not self.collision_matrix[tile_y][tile_x]
        return False


class WorldMapRegistry:
    """Generates and provides static layout configurations for the 8 realms."""

    @staticmethod
    def build_oakhaven_layout() -> RegionalMapLayout:
        w, h = 50, 50
        collisions = [[False for _ in range(w)] for _ in range(h)]
        # Outer boundary borders
        for x in range(w):
            collisions[0][x] = True
            collisions[h-1][x] = True
        for y in range(h):
            collisions[y][0] = True
            collisions[y][w-1] = True

        # Lake obstacle
        for y in range(12, 20):
            for x in range(15, 25):
                collisions[y][x] = True

        return RegionalMapLayout(
            region_id="oakhaven_vale",
            region_name="Oakhaven Vale Meadows",
            width=w,
            height=h,
            spawn_point=Vector2(450, 450),
            dungeon_entrances=[("dungeon_catacombs", Vector2(800, 200))],
            exit_portals=[
                ("whispering_woods", Vector2(1500, 800), Vector2(100, 800)),
                ("sunken_mire", Vector2(800, 1500), Vector2(800, 100)),
            ],
            collision_matrix=collisions
        )

    @staticmethod
    def build_whispering_woods_layout() -> RegionalMapLayout:
        w, h = 50, 50
        collisions = [[False for _ in range(w)] for _ in range(h)]
        for x in range(w):
            collisions[0][x] = True
            collisions[h-1][x] = True
        for y in range(h):
            collisions[y][0] = True
            collisions[y][w-1] = True

        # Dense trees
        for y in range(5, 45, 3):
            for x in range(5, 45, 3):
                collisions[y][x] = True

        return RegionalMapLayout(
            region_id="whispering_woods",
            region_name="Whispering Woods Ancient Canopy",
            width=w,
            height=h,
            spawn_point=Vector2(150, 800),
            dungeon_entrances=[("dungeon_grove_sanctum", Vector2(900, 900))],
            exit_portals=[
                ("oakhaven_vale", Vector2(50, 800), Vector2(1450, 800)),
                ("frostpeak_crags", Vector2(800, 50), Vector2(800, 1450)),
            ],
            collision_matrix=collisions
        )
