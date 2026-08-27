"""
Mythic Realms - Layered 2D Tilemap Container
============================================
Multi-layered grid representation (Ground, Objects, Collision, Decals)
with tile queries, collision bounding box extraction, and coordinate conversion.
"""

from typing import Dict, List, Optional, Tuple

from mythic_realms.math_2d.rect import Rect
from mythic_realms.math_2d.vector2 import Vector2
from mythic_realms.world.tile import TileProperties, TileRegistry, TileType


class Tilemap:
    """Represents a 2D tilemap grid with layered tiles and collision queries."""
    def __init__(self, width: int, height: int, tile_size: int = 32):
        self.width = width
        self.height = height
        self.tile_size = tile_size

        # Layer grids: (x, y) -> TileType
        self.ground_layer: List[List[TileType]] = [
            [TileType.GRASS for _ in range(width)] for _ in range(height)
        ]
        self.object_layer: List[List[Optional[TileType]]] = [
            [None for _ in range(width)] for _ in range(height)
        ]

    def set_tile(self, x: int, y: int, tile_type: TileType, layer: str = "ground") -> None:
        if not (0 <= x < self.width and 0 <= y < self.height):
            return
        if layer == "ground":
            self.ground_layer[y][x] = tile_type
        elif layer == "object":
            self.object_layer[y][x] = tile_type

    def get_tile(self, x: int, y: int, layer: str = "ground") -> Optional[TileType]:
        if not (0 <= x < self.width and 0 <= y < self.height):
            return None
        if layer == "ground":
            return self.ground_layer[y][x]
        elif layer == "object":
            return self.object_layer[y][x]
        return None

    def is_walkable(self, x: int, y: int) -> bool:
        """Check if grid cell (x, y) is in-bounds and not solid in any layer."""
        if not (0 <= x < self.width and 0 <= y < self.height):
            return False

        # Check object layer first (e.g. walls, trees)
        obj = self.object_layer[y][x]
        if obj is not None:
            props = TileRegistry.get(obj)
            if props.is_solid:
                return False

        # Check ground layer (e.g. water, lava, void)
        ground = self.ground_layer[y][x]
        props = TileRegistry.get(ground)
        return not props.is_solid

    def get_movement_cost(self, x: int, y: int) -> float:
        if not (0 <= x < self.width and 0 <= y < self.height):
            return float("inf")

        obj = self.object_layer[y][x]
        if obj is not None:
            return TileRegistry.get(obj).movement_cost

        return TileRegistry.get(self.ground_layer[y][x]).movement_cost

    def world_to_grid(self, world_pos: Vector2) -> Tuple[int, int]:
        gx = int(world_pos.x // self.tile_size)
        gy = int(world_pos.y // self.tile_size)
        return (gx, gy)

    def grid_to_world_center(self, gx: int, gy: int) -> Vector2:
        return Vector2(
            gx * self.tile_size + self.tile_size * 0.5,
            gy * self.tile_size + self.tile_size * 0.5
        )

    def get_colliding_rects_in_bounds(self, bounds: Rect) -> List[Rect]:
        """Find all solid tile bounding boxes overlapping with given world Rect."""
        min_gx = max(0, int(bounds.left // self.tile_size))
        max_gx = min(self.width - 1, int(bounds.right // self.tile_size))
        min_gy = max(0, int(bounds.top // self.tile_size))
        max_gy = min(self.height - 1, int(bounds.bottom // self.tile_size))

        solid_rects = []
        for gy in range(min_gy, max_gy + 1):
            for gx in range(min_gx, max_gx + 1):
                if not self.is_walkable(gx, gy):
                    tile_rect = Rect(
                        gx * self.tile_size,
                        gy * self.tile_size,
                        self.tile_size,
                        self.tile_size
                    )
                    if tile_rect.intersects(bounds):
                        solid_rects.append(tile_rect)

        return solid_rects
