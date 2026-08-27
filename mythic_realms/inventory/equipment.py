"""
Mythic Realms - Equipment & Gear Model
======================================
Weapons, Armor, Shields, and Accessories with attribute modifiers and durability.
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Dict, List, Optional

from mythic_realms.combat.damage import DamageType
from mythic_realms.entities.stats import StatModifier, StatType
from mythic_realms.inventory.item import Item, ItemCategory, ItemRarity


class EquipSlot(str, Enum):
    MAIN_HAND = "MAIN_HAND"
    OFF_HAND = "OFF_HAND"
    HELMET = "HELMET"
    CHESTPLATE = "CHESTPLATE"
    LEGGINGS = "LEGGINGS"
    BOOTS = "BOOTS"
    AMULET = "AMULET"
    RING_1 = "RING_1"
    RING_2 = "RING_2"


@dataclass
class Equipment(Item):
    slot: EquipSlot = EquipSlot.MAIN_HAND
    attack_power: float = 0.0
    magic_power: float = 0.0
    armor_rating: float = 0.0
    magic_resist: float = 0.0
    weapon_damage_type: DamageType = DamageType.PHYSICAL
    stat_modifiers: List[StatModifier] = field(default_factory=list)
    durability: float = 100.0
    max_durability: float = 100.0
    required_level: int = 1

    def __post_init__(self):
        self.max_stack = 1
