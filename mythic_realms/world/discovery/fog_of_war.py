"""
Mythic Realms - Fog of War & Discovery Tracking
===============================================
Grid exploration bitmask, sector discovery percent, and map points of interest.
"""

from dataclasses import dataclass
from typing import Dict, List, Set, Tuple

from mythic_realms.math_2d.vector2 import Vector2


@dataclass
class PointOfInterest:
    id: str
    name: str
    position: Vector2
    category: str = "landmark" # town, dungeon, shrine, portal
    is_discovered: bool = False


class FogOfWarTracker:
    def __init__(self, region_width_tiles: int = 50, region_height_tiles: int = 50, sector_size: int = 5):
        self.sector_cols = (region_width_tiles + sector_size - 1) // sector_size
        self.sector_rows = (region_height_tiles + sector_size - 1) // sector_size
        self.sector_size = sector_size
        self.explored_sectors: Set[Tuple[int, int]] = set()
        self.points_of_interest: Dict[str, PointOfInterest] = {}

    def add_poi(self, poi: PointOfInterest) -> None:
        self.points_of_interest[poi.id] = poi

    def reveal_area(self, world_pos: Vector2, tile_size: float = 32.0, reveal_radius_tiles: int = 6) -> List[str]:
        """Reveal sectors around world position. Returns list of newly discovered POI names."""
        newly_discovered = []
        center_tx = int(world_pos.x // tile_size)
        center_ty = int(world_pos.y // tile_size)

        for dy in range(-reveal_radius_tiles, reveal_radius_tiles + 1):
            for dx in range(-reveal_radius_tiles, reveal_radius_tiles + 1):
                tx = center_tx + dx
                ty = center_ty + dy
                if tx >= 0 and ty >= 0:
                    sx = tx // self.sector_size
                    sy = ty // self.sector_size
                    self.explored_sectors.add((sx, sy))

        # Check POIs within vision
        for poi in self.points_of_interest.values():
            if not poi.is_discovered and world_pos.distance_to(poi.position) <= (reveal_radius_tiles * tile_size):
                poi.is_discovered = True
                newly_discovered.append(poi.name)

        return newly_discovered

    @property
    def exploration_percentage(self) -> float:
        total_sectors = max(1, self.sector_cols * self.sector_rows)
        return (len(self.explored_sectors) / total_sectors) * 100.0
