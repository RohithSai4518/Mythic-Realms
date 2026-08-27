"""
Mythic Realms - Crafting Recipe Model
=====================================
Declarative recipe structure with ingredient maps and station requirements.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional

from mythic_realms.crafting.crafting_station import CraftingStationType


@dataclass
class RecipeIngredient:
    item_id: str
    quantity: int = 1


@dataclass
class Recipe:
    id: str
    name: str
    result_item_id: str
    result_count: int = 1
    required_station: CraftingStationType = CraftingStationType.WORKBENCH
    required_level: int = 1
    ingredients: List[RecipeIngredient] = field(default_factory=list)
    crafting_time: float = 1.0
    description: str = ""


@dataclass
class CraftingRecipe:
    id: str
    name: str
    station: CraftingStationType
    required_level: int
    ingredients: Dict[str, int] # item_id -> quantity required
    output_item_id: str
    output_quantity: int = 1
    crafting_time: float = 1.0
    description: str = ""
