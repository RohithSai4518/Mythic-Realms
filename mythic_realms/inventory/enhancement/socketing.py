"""
Mythic Realms - Gem Socketing & Enchantment System
==================================================
Allows slotting magical gemstones and runes into weapons/armor for bonus stats.
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Dict, List, Optional

from mythic_realms.entities.stats import StatModifier, StatType
from mythic_realms.inventory.equipment import Equipment
from mythic_realms.inventory.item import Item, ItemCategory, ItemRarity


class GemType(str, Enum):
    RUBY = "Ruby"           # +Attack Power / Fire Resistance
    SAPPHIRE = "Sapphire"   # +Mana / Frost Resistance
    EMERALD = "Emerald"     # +Agility / Poison Resistance
    TOPAZ = "Topaz"         # +Stamina / Shock Resistance
    DIAMOND = "Diamond"     # +All Attributes / Armor Rating


@dataclass
class GemItem(Item):
    gem_type: GemType = GemType.RUBY
    bonus_modifiers: List[StatModifier] = field(default_factory=list)

    def __post_init__(self):
        self.category = ItemCategory.MATERIAL
        self.max_stack = 20


class SocketingSystem:
    @staticmethod
    def can_socket(gear: Equipment, gem: GemItem) -> bool:
        # Check if equipment has open socket slot
        return gear.rarity in (ItemRarity.RARE, ItemRarity.EPIC, ItemRarity.ASTRAL)

    @classmethod
    def insert_gem(cls, gear: Equipment, gem: GemItem) -> bool:
        if not cls.can_socket(gear, gem):
            return False

        for mod in gem.bonus_modifiers:
            gear.stat_modifiers.append(mod)
        return True
