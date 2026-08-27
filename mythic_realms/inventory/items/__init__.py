"""
Mythic Realms - Item Catalogues Package
=======================================
"""

from mythic_realms.inventory.items.armor_catalogue import (
    ArmorCatalogue,
    ConsumablesCatalogue,
    MaterialsCatalogue,
)
from mythic_realms.inventory.items.weapons_catalogue import WeaponsCatalogue

__all__ = [
    "WeaponsCatalogue",
    "ArmorCatalogue",
    "ConsumablesCatalogue",
    "MaterialsCatalogue",
]
