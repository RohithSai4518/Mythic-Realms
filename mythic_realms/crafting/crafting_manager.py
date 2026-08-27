"""
Mythic Realms - Master Crafting Manager
=======================================
Validates ingredient requirements, recipe unlocking, station proximity,
and executes item synthesis into inventory.
"""

from typing import Dict, List, Optional, Set

from mythic_realms.core.events import EventBus, ItemCollectedEvent
from mythic_realms.crafting.crafting_station import CraftingStationType
from mythic_realms.crafting.recipe import CraftingRecipe
from mythic_realms.crafting.recipe_database import RecipeDatabase
from mythic_realms.inventory.container import InventoryContainer
from mythic_realms.inventory.item_database import ItemDatabase


class CraftingManager:
    """Orchestrates crafting checks, ingredient consumption, and item production."""
    def __init__(self, inventory: InventoryContainer):
        self.inventory = inventory
        self.unlocked_recipes: Set[str] = set()
        self.event_bus = EventBus.get_instance()
        self._unlock_default_recipes()

    def _unlock_default_recipes(self) -> None:
        for r in RecipeDatabase.get_all_recipes():
            self.unlocked_recipes.add(r.id)

    def can_craft(self, recipe_id: str, available_station: CraftingStationType = CraftingStationType.HANDS, player_level: int = 1) -> bool:
        recipe = RecipeDatabase.get_recipe(recipe_id)
        if not recipe or recipe_id not in self.unlocked_recipes:
            return False

        if player_level < recipe.required_level:
            return False

        # Station check (HANDS can craft anywhere; otherwise must match)
        if recipe.station != CraftingStationType.HANDS and recipe.station != available_station:
            return False

        # Check ingredient quantities in inventory
        for mat_id, count in recipe.ingredients.items():
            if self.inventory.count_item(mat_id) < count:
                return False

        return True

    def craft(self, recipe_id: str, available_station: CraftingStationType = CraftingStationType.HANDS, player_level: int = 1) -> bool:
        """Consume materials and award crafted item to inventory."""
        if not self.can_craft(recipe_id, available_station, player_level):
            return False

        recipe = RecipeDatabase.get_recipe(recipe_id)
        if not recipe:
            return False

        # Consume ingredients
        for mat_id, count in recipe.ingredients.items():
            self.inventory.remove_item(mat_id, count)

        # Produce output item
        output_item = ItemDatabase.get_item(recipe.output_item_id)
        if output_item:
            self.inventory.add_item(output_item, recipe.output_quantity)
            self.event_bus.dispatch(
                ItemCollectedEvent(
                    item_id=output_item.id,
                    quantity=recipe.output_quantity,
                    collector_id="player"
                )
            )

        return True
