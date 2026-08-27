"""
Mythic Realms - Item Definitions & Categories
=============================================
Item rarity tiers, categories, valuation, stacking limits, and weight.
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Dict, Optional


class ItemRarity(str, Enum):
    COMMON = "COMMON"         # Gray
    UNCOMMON = "UNCOMMON"     # Green
    RARE = "RARE"             # Blue
    EPIC = "EPIC"             # Purple
    LEGENDARY = "LEGENDARY"   # Orange
    ASTRAL = "ASTRAL"         # Cyan / Iridescent


class ItemCategory(str, Enum):
    WEAPON = "WEAPON"
    ARMOR = "ARMOR"
    SHIELD = "SHIELD"
    ACCESSORY = "ACCESSORY"
    CONSUMABLE = "CONSUMABLE"
    MATERIAL = "MATERIAL"
    QUEST_ITEM = "QUEST_ITEM"


@dataclass
class Item:
    id: str
    name: str
    description: str
    category: ItemCategory = ItemCategory.MATERIAL
    rarity: ItemRarity = ItemRarity.COMMON
    gold_value: int = 10
    max_stack: int = 1
    weight: float = 1.0
    icon_char: str = "?"
    color_hex: str = "#FFFFFF"

    def get_color(self) -> str:
        rarity_colors = {
            ItemRarity.COMMON: "#B0BEC5",
            ItemRarity.UNCOMMON: "#4CAF50",
            ItemRarity.RARE: "#2196F3",
            ItemRarity.EPIC: "#9C27B0",
            ItemRarity.LEGENDARY: "#FF9800",
            ItemRarity.ASTRAL: "#00E5FF",
        }
        return rarity_colors.get(self.rarity, "#FFFFFF")
