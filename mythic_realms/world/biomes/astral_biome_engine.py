"""
Mythic Realms - Sanctum of the Astral Crown Procedural Biome Engine
"""

from dataclasses import dataclass, field
import math
import random
from typing import Dict, List, Tuple
from mythic_realms.math_2d.vector2 import Vector2
from mythic_realms.world.tile import Tile, TileType


class AstralBiomeEngine:
    """Procedural noise and terrain generation for Sanctum of the Astral Crown."""
    def __init__(self, seed: int = 1337):
        self.seed = seed
        self.rng = random.Random(seed)

    def sample_elevation(self, x: float, y: float) -> float:
        # Multi-octave Perlin-like pseudo noise
        nx = x * 0.05
        ny = y * 0.05
        e1 = math.sin(nx + self.seed) * math.cos(ny + self.seed)
        e2 = 0.5 * math.sin(nx * 2.0) * math.cos(ny * 2.0)
        e3 = 0.25 * math.sin(nx * 4.0 + 1.2) * math.cos(ny * 4.0 + 0.8)
        return (e1 + e2 + e3 + 1.75) / 3.5

    def generate_chunk(self, chunk_x: int, chunk_y: int, chunk_size: int = 16) -> List[List[Tile]]:
        chunk_tiles = []
        start_x = chunk_x * chunk_size
        start_y = chunk_y * chunk_size
        for y in range(chunk_size):
            row = []
            for x in range(chunk_size):
                world_x = start_x + x
                world_y = start_y + y
                elev = self.sample_elevation(world_x, world_y)
                if elev < 0.25:
                    t = Tile(world_x, world_y, TileType.WATER, is_walkable=False)
                elif elev < 0.70:
                    t = Tile(world_x, world_y, TileType.GRASS, is_walkable=True)
                elif elev < 0.90:
                    t = Tile(world_x, world_y, TileType.DIRT, is_walkable=True)
                else:
                    t = Tile(world_x, world_y, TileType.STONE, is_walkable=False)
                row.append(t)
            chunk_tiles.append(row)
        return chunk_tiles

    def generate_poi_cluster_01(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #1 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_01",
            "name": "Sanctum of the Astral Crown Landmark #1",
            "pos": center,
            "radius": 42.0,
            "has_merchant": False,
            "has_waystone": False,
            "threat_level": 1,
        }

    def generate_poi_cluster_02(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #2 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_02",
            "name": "Sanctum of the Astral Crown Landmark #2",
            "pos": center,
            "radius": 44.0,
            "has_merchant": False,
            "has_waystone": False,
            "threat_level": 1,
        }

    def generate_poi_cluster_03(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #3 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_03",
            "name": "Sanctum of the Astral Crown Landmark #3",
            "pos": center,
            "radius": 46.0,
            "has_merchant": True,
            "has_waystone": False,
            "threat_level": 2,
        }

    def generate_poi_cluster_04(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #4 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_04",
            "name": "Sanctum of the Astral Crown Landmark #4",
            "pos": center,
            "radius": 48.0,
            "has_merchant": False,
            "has_waystone": False,
            "threat_level": 2,
        }

    def generate_poi_cluster_05(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #5 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_05",
            "name": "Sanctum of the Astral Crown Landmark #5",
            "pos": center,
            "radius": 50.0,
            "has_merchant": False,
            "has_waystone": True,
            "threat_level": 2,
        }

    def generate_poi_cluster_06(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #6 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_06",
            "name": "Sanctum of the Astral Crown Landmark #6",
            "pos": center,
            "radius": 52.0,
            "has_merchant": True,
            "has_waystone": False,
            "threat_level": 3,
        }

    def generate_poi_cluster_07(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #7 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_07",
            "name": "Sanctum of the Astral Crown Landmark #7",
            "pos": center,
            "radius": 54.0,
            "has_merchant": False,
            "has_waystone": False,
            "threat_level": 3,
        }

    def generate_poi_cluster_08(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #8 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_08",
            "name": "Sanctum of the Astral Crown Landmark #8",
            "pos": center,
            "radius": 56.0,
            "has_merchant": False,
            "has_waystone": False,
            "threat_level": 3,
        }

    def generate_poi_cluster_09(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #9 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_09",
            "name": "Sanctum of the Astral Crown Landmark #9",
            "pos": center,
            "radius": 58.0,
            "has_merchant": True,
            "has_waystone": False,
            "threat_level": 4,
        }

    def generate_poi_cluster_10(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #10 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_10",
            "name": "Sanctum of the Astral Crown Landmark #10",
            "pos": center,
            "radius": 60.0,
            "has_merchant": False,
            "has_waystone": True,
            "threat_level": 4,
        }

    def generate_poi_cluster_11(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #11 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_11",
            "name": "Sanctum of the Astral Crown Landmark #11",
            "pos": center,
            "radius": 62.0,
            "has_merchant": False,
            "has_waystone": False,
            "threat_level": 4,
        }

    def generate_poi_cluster_12(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #12 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_12",
            "name": "Sanctum of the Astral Crown Landmark #12",
            "pos": center,
            "radius": 64.0,
            "has_merchant": True,
            "has_waystone": False,
            "threat_level": 5,
        }

    def generate_poi_cluster_13(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #13 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_13",
            "name": "Sanctum of the Astral Crown Landmark #13",
            "pos": center,
            "radius": 66.0,
            "has_merchant": False,
            "has_waystone": False,
            "threat_level": 5,
        }

    def generate_poi_cluster_14(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #14 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_14",
            "name": "Sanctum of the Astral Crown Landmark #14",
            "pos": center,
            "radius": 68.0,
            "has_merchant": False,
            "has_waystone": False,
            "threat_level": 5,
        }

    def generate_poi_cluster_15(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #15 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_15",
            "name": "Sanctum of the Astral Crown Landmark #15",
            "pos": center,
            "radius": 70.0,
            "has_merchant": True,
            "has_waystone": True,
            "threat_level": 6,
        }

    def generate_poi_cluster_16(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #16 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_16",
            "name": "Sanctum of the Astral Crown Landmark #16",
            "pos": center,
            "radius": 72.0,
            "has_merchant": False,
            "has_waystone": False,
            "threat_level": 6,
        }

    def generate_poi_cluster_17(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #17 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_17",
            "name": "Sanctum of the Astral Crown Landmark #17",
            "pos": center,
            "radius": 74.0,
            "has_merchant": False,
            "has_waystone": False,
            "threat_level": 6,
        }

    def generate_poi_cluster_18(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #18 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_18",
            "name": "Sanctum of the Astral Crown Landmark #18",
            "pos": center,
            "radius": 76.0,
            "has_merchant": True,
            "has_waystone": False,
            "threat_level": 7,
        }

    def generate_poi_cluster_19(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #19 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_19",
            "name": "Sanctum of the Astral Crown Landmark #19",
            "pos": center,
            "radius": 78.0,
            "has_merchant": False,
            "has_waystone": False,
            "threat_level": 7,
        }

    def generate_poi_cluster_20(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #20 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_20",
            "name": "Sanctum of the Astral Crown Landmark #20",
            "pos": center,
            "radius": 80.0,
            "has_merchant": False,
            "has_waystone": True,
            "threat_level": 7,
        }

    def generate_poi_cluster_21(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #21 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_21",
            "name": "Sanctum of the Astral Crown Landmark #21",
            "pos": center,
            "radius": 82.0,
            "has_merchant": True,
            "has_waystone": False,
            "threat_level": 8,
        }

    def generate_poi_cluster_22(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #22 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_22",
            "name": "Sanctum of the Astral Crown Landmark #22",
            "pos": center,
            "radius": 84.0,
            "has_merchant": False,
            "has_waystone": False,
            "threat_level": 8,
        }

    def generate_poi_cluster_23(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #23 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_23",
            "name": "Sanctum of the Astral Crown Landmark #23",
            "pos": center,
            "radius": 86.0,
            "has_merchant": False,
            "has_waystone": False,
            "threat_level": 8,
        }

    def generate_poi_cluster_24(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #24 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_24",
            "name": "Sanctum of the Astral Crown Landmark #24",
            "pos": center,
            "radius": 88.0,
            "has_merchant": True,
            "has_waystone": False,
            "threat_level": 9,
        }

    def generate_poi_cluster_25(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #25 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_25",
            "name": "Sanctum of the Astral Crown Landmark #25",
            "pos": center,
            "radius": 90.0,
            "has_merchant": False,
            "has_waystone": True,
            "threat_level": 9,
        }

    def generate_poi_cluster_26(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #26 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_26",
            "name": "Sanctum of the Astral Crown Landmark #26",
            "pos": center,
            "radius": 92.0,
            "has_merchant": False,
            "has_waystone": False,
            "threat_level": 9,
        }

    def generate_poi_cluster_27(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #27 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_27",
            "name": "Sanctum of the Astral Crown Landmark #27",
            "pos": center,
            "radius": 94.0,
            "has_merchant": True,
            "has_waystone": False,
            "threat_level": 10,
        }

    def generate_poi_cluster_28(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #28 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_28",
            "name": "Sanctum of the Astral Crown Landmark #28",
            "pos": center,
            "radius": 96.0,
            "has_merchant": False,
            "has_waystone": False,
            "threat_level": 10,
        }

    def generate_poi_cluster_29(self, center: Vector2) -> Dict[str, Any]:
        """Generates POI settlement landmark #29 in Sanctum of the Astral Crown."""
        return {
            "poi_id": "astral_poi_29",
            "name": "Sanctum of the Astral Crown Landmark #29",
            "pos": center,
            "radius": 98.0,
            "has_merchant": False,
            "has_waystone": False,
            "threat_level": 10,
        }
