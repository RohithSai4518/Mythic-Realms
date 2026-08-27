"""
Mythic Realms - Tile Definitions & Properties
=============================================
Tile types, solidity flags, movement traversal friction/costs,
and environmental hazard damage.
"""

from dataclasses import dataclass
from enum import Enum, auto
from typing import Dict


class TileType(str, Enum):
    # Walkable Terrains
    GRASS = "GRASS"
    DIRT = "DIRT"
    STONE_PATH = "STONE_PATH"
    SAND = "SAND"
    SNOW = "SNOW"
    SWAMP_MUD = "SWAMP_MUD"
    DUNGEON_FLOOR = "DUNGEON_FLOOR"
    WOOD_PLANKS = "WOOD_PLANKS"
    ASTRAL_TILES = "ASTRAL_TILES"

    # Obstacles / Impassable
    WATER = "WATER"
    LAVA = "LAVA"
    WALL_STONE = "WALL_STONE"
    WALL_WOOD = "WALL_WOOD"
    WALL_DUNGEON = "WALL_DUNGEON"
    TREE_TRUNK = "TREE_TRUNK"
    VOID_CHASM = "VOID_CHASM"


@dataclass(frozen=True, slots=True)
class TileProperties:
    tile_type: TileType
    is_solid: bool
    movement_cost: float = 1.0
    damage_per_second: float = 0.0
    friction: float = 0.88
    color_hex: str = "#444444"


class TileRegistry:
    """Catalogue of standard tile attributes across all biomes."""
    _properties: Dict[TileType, TileProperties] = {
        TileType.GRASS: TileProperties(TileType.GRASS, is_solid=False, movement_cost=1.0, color_hex="#2E7D32"),
        TileType.DIRT: TileProperties(TileType.DIRT, is_solid=False, movement_cost=1.1, color_hex="#795548"),
        TileType.STONE_PATH: TileProperties(TileType.STONE_PATH, is_solid=False, movement_cost=0.85, color_hex="#9E9E9E"),
        TileType.SAND: TileProperties(TileType.SAND, is_solid=False, movement_cost=1.3, color_hex="#FDD835"),
        TileType.SNOW: TileProperties(TileType.SNOW, is_solid=False, movement_cost=1.4, color_hex="#E0F7FA"),
        TileType.SWAMP_MUD: TileProperties(TileType.SWAMP_MUD, is_solid=False, movement_cost=1.6, color_hex="#33691E"),
        TileType.DUNGEON_FLOOR: TileProperties(TileType.DUNGEON_FLOOR, is_solid=False, movement_cost=1.0, color_hex="#616161"),
        TileType.WOOD_PLANKS: TileProperties(TileType.WOOD_PLANKS, is_solid=False, movement_cost=0.9, color_hex="#8D6E63"),
        TileType.ASTRAL_TILES: TileProperties(TileType.ASTRAL_TILES, is_solid=False, movement_cost=0.95, color_hex="#6A1B9A"),

        TileType.WATER: TileProperties(TileType.WATER, is_solid=True, color_hex="#0288D1"),
        TileType.LAVA: TileProperties(TileType.LAVA, is_solid=True, damage_per_second=25.0, color_hex="#D84315"),
        TileType.WALL_STONE: TileProperties(TileType.WALL_STONE, is_solid=True, color_hex="#424242"),
        TileType.WALL_WOOD: TileProperties(TileType.WALL_WOOD, is_solid=True, color_hex="#5D4037"),
        TileType.WALL_DUNGEON: TileProperties(TileType.WALL_DUNGEON, is_solid=True, color_hex="#212121"),
        TileType.TREE_TRUNK: TileProperties(TileType.TREE_TRUNK, is_solid=True, color_hex="#1B5E20"),
        TileType.VOID_CHASM: TileProperties(TileType.VOID_CHASM, is_solid=True, color_hex="#000000"),
    }

    @classmethod
    def get(cls, tile_type: TileType) -> TileProperties:
        return cls._properties.get(tile_type, cls._properties[TileType.GRASS])
