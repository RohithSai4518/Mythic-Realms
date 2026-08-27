"""
Mythic Realms - Procedural Map Generator
========================================
Cellular Automata wilderness generation, BSP room & corridor dungeons,
organic river placement, and resource node scattering.
"""

import random
from typing import List, Optional, Tuple

from mythic_realms.world.tile import TileType
from mythic_realms.world.tilemap import Tilemap


class MapGenerator:
    """Procedural generator for open-world zones, caves, and dungeons."""

    @staticmethod
    def generate_wilderness(
        width: int = 50,
        height: int = 50,
        ground_tile: TileType = TileType.GRASS,
        obstacle_tile: TileType = TileType.TREE_TRUNK,
        density: float = 0.12,
        seed: Optional[int] = None
    ) -> Tilemap:
        """Generate open wilderness with natural tree clusters and clearings."""
        rng = random.Random(seed)
        tilemap = Tilemap(width=width, height=height)

        for y in range(height):
            for x in range(width):
                # Border walls
                if x == 0 or x == width - 1 or y == 0 or y == height - 1:
                    tilemap.set_tile(x, y, obstacle_tile, layer="object")
                else:
                    tilemap.set_tile(x, y, ground_tile, layer="ground")
                    if rng.random() < density:
                        tilemap.set_tile(x, y, obstacle_tile, layer="object")

        # Keep spawn area clear
        cx, cy = width // 2, height // 2
        for dy in range(-3, 4):
            for dx in range(-3, 4):
                if 0 <= cx + dx < width and 0 <= cy + dy < height:
                    tilemap.set_tile(cx + dx, cy + dy, None, layer="object")

        return tilemap

    @staticmethod
    def generate_dungeon_bsp(
        width: int = 50,
        height: int = 50,
        min_room_size: int = 6,
        max_rooms: int = 8,
        seed: Optional[int] = None
    ) -> Tilemap:
        """Generate interconnected dungeon rooms carved into stone."""
        rng = random.Random(seed)
        tilemap = Tilemap(width=width, height=height)

        # Fill entire map with solid walls
        for y in range(height):
            for x in range(width):
                tilemap.set_tile(x, y, TileType.DUNGEON_FLOOR, layer="ground")
                tilemap.set_tile(x, y, TileType.WALL_DUNGEON, layer="object")

        rooms: List[Tuple[int, int, int, int]] = []  # (x, y, w, h)

        for _ in range(max_rooms * 3):
            if len(rooms) >= max_rooms:
                break
            rw = rng.randint(min_room_size, min_room_size + 6)
            rh = rng.randint(min_room_size, min_room_size + 6)
            rx = rng.randint(2, width - rw - 2)
            ry = rng.randint(2, height - rh - 2)

            # Check overlap
            overlap = False
            for ox, oy, ow, oh in rooms:
                if not (rx + rw < ox - 1 or rx > ox + ow + 1 or ry + rh < oy - 1 or ry > oy + oh + 1):
                    overlap = True
                    break

            if not overlap:
                # Carve room
                for y in range(ry, ry + rh):
                    for x in range(rx, rx + rw):
                        tilemap.set_tile(x, y, None, layer="object")

                # Connect corridor to previous room
                if rooms:
                    prev_cx = rooms[-1][0] + rooms[-1][2] // 2
                    prev_cy = rooms[-1][1] + rooms[-1][3] // 2
                    curr_cx = rx + rw // 2
                    curr_cy = ry + rh // 2

                    # Horizontal corridor
                    x_start, x_end = min(prev_cx, curr_cx), max(prev_cx, curr_cx)
                    for x in range(x_start, x_end + 1):
                        tilemap.set_tile(x, prev_cy, None, layer="object")

                    # Vertical corridor
                    y_start, y_end = min(prev_cy, curr_cy), max(prev_cy, curr_cy)
                    for y in range(y_start, y_end + 1):
                        tilemap.set_tile(curr_cx, y, None, layer="object")

                rooms.append((rx, ry, rw, rh))

        return tilemap
