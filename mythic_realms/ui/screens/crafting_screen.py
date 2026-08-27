"""
Mythic Realms - Crafting Station & Workshop Interface Screen
============================================================
Recipe selection, ingredient requirements checklist, station tiers, and batch crafting.
"""

from typing import Any, Dict, List, Optional

from mythic_realms.core.scenes.scene import Scene
from mythic_realms.crafting.crafting_manager import CraftingManager
from mythic_realms.crafting.crafting_station import CraftingStationType
from mythic_realms.crafting.recipe import Recipe


class CraftingScreen(Scene):
    def __init__(self, scene_id: str = "screen_crafting"):
        super().__init__(scene_id, "Artisan Crafting Workshop")
        self.is_transparent = True
        self.station_type: CraftingStationType = CraftingStationType.WORKBENCH
        self.selected_recipe_idx: int = 0
        self.crafting_manager: Optional[CraftingManager] = None
        self.player_ref: Optional[Any] = None

    def on_enter(self, **kwargs: Any) -> None:
        super().on_enter(**kwargs)
        self.station_type = kwargs.get("station_type", CraftingStationType.WORKBENCH)
        self.crafting_manager = kwargs.get("crafting_manager")
        self.player_ref = kwargs.get("player")
        self.selected_recipe_idx = 0

    def get_available_recipes(self) -> List[Recipe]:
        if not self.crafting_manager:
            return []
        return self.crafting_manager.get_recipes_for_station(self.station_type)

    def get_selected_recipe(self) -> Optional[Recipe]:
        recipes = self.get_available_recipes()
        if 0 <= self.selected_recipe_idx < len(recipes):
            return recipes[self.selected_recipe_idx]
        return None

    def handle_input(self, action: str, data: Any = None) -> bool:
        recipes = self.get_available_recipes()
        if not recipes:
            return False

        if action == "NAV_DOWN":
            self.selected_recipe_idx = (self.selected_recipe_idx + 1) % len(recipes)
            return True
        elif action == "NAV_UP":
            self.selected_recipe_idx = (self.selected_recipe_idx - 1) % len(recipes)
            return True
        elif action == "CRAFT_ITEM":
            selected = self.get_selected_recipe()
            if selected and self.crafting_manager and self.player_ref:
                self.crafting_manager.craft_recipe(selected.id, self.player_ref)
            return True
        return False

    def update(self, dt: float) -> None:
        super().update(dt)

    def render(self, renderer: Any) -> None:
        pass
