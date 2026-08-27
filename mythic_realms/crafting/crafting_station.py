"""
Mythic Realms - Crafting Station Types
======================================
Defines workshop types required for specialized crafting tiers.
"""

from enum import Enum, auto


class CraftingStationType(str, Enum):
    HANDS = "HANDS"                  # Basic survival crafting anywhere
    WORKBENCH = "WORKBENCH"          # Tools, bows, arrows, leather gear
    BLACKSMITH_FORGE = "FORGE"       # Iron/Steel weapons and plate armor
    ALCHEMY_LAB = "ALCHEMY_LAB"      # Potions, elixirs, poisons
    ENCHANTING_ALTAR = "ALTAR"       # Astral gear and runic imbuements
