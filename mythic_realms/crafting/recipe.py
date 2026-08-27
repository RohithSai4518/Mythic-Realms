"""
Mythic Realms - Crafting Recipe Model
=====================================
Declarative recipe structure with ingredient maps and station requirements.
"""

from dataclasses import dataclass, field
from typing import Dict

from mythic_realms.crafting.crafting_station import CraftingStationType


@dataclass
class CraftingRecipe:
    id: str
    name: str
    station: CraftingStationType
    required_level: int
    ingredients: Dict[str, int]  # item_id -> quantity required
    output_item_id: str
    output_quantity: int = 1
    crafting_time: float = 1.0
    description: str = ""
