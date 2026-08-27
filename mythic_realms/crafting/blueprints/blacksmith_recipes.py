"""
Mythic Realms - Blacksmithing & Armor Forging Blueprints
========================================================
Comprehensive recipe catalog for weapons, heavy plate, shields, and reinforcing alloys.
"""

from typing import List

from mythic_realms.crafting.crafting_station import CraftingStationType
from mythic_realms.crafting.recipe import Recipe, RecipeIngredient


class BlacksmithingRecipes:
    @staticmethod
    def get_recipes() -> List[Recipe]:
        return [
            # TIER 1: IRON FORGING
            Recipe(
                id="recipe_iron_broadsword",
                name="Forged Iron Broadsword",
                result_item_id="iron_broadsword",
                result_count=1,
                required_station=CraftingStationType.FORGE,
                required_level=1,
                ingredients=[
                    RecipeIngredient("item_iron_ore", 4),
                    RecipeIngredient("item_oak_wood", 2),
                ],
                crafting_time=2.0
            ),
            Recipe(
                id="recipe_iron_plate_armor",
                name="Iron Plate Cuirass",
                result_item_id="iron_plate_armor",
                result_count=1,
                required_station=CraftingStationType.FORGE,
                required_level=2,
                ingredients=[
                    RecipeIngredient("item_iron_ore", 8),
                    RecipeIngredient("item_leather_scraps", 4),
                ],
                crafting_time=3.5
            ),
            Recipe(
                id="recipe_iron_shield",
                name="Reinforced Iron Kite Shield",
                result_item_id="iron_shield",
                result_count=1,
                required_station=CraftingStationType.FORGE,
                required_level=2,
                ingredients=[
                    RecipeIngredient("item_iron_ore", 5),
                    RecipeIngredient("item_oak_wood", 3),
                ],
                crafting_time=2.5
            ),

            # TIER 2: STEEL & SHADOW METAL
            Recipe(
                id="recipe_steel_longsword",
                name="Tempered Steel Longsword",
                result_item_id="steel_longsword",
                result_count=1,
                required_station=CraftingStationType.FORGE,
                required_level=5,
                ingredients=[
                    RecipeIngredient("item_steel_ingot", 4),
                    RecipeIngredient("item_leather_strips", 2),
                    RecipeIngredient("item_coal", 3),
                ],
                crafting_time=4.0
            ),
            Recipe(
                id="recipe_shadow_dagger",
                name="Shadowfang Stiletto",
                result_item_id="shadow_dagger",
                result_count=1,
                required_station=CraftingStationType.FORGE,
                required_level=6,
                ingredients=[
                    RecipeIngredient("item_steel_ingot", 2),
                    RecipeIngredient("item_shadow_essence", 3),
                    RecipeIngredient("item_venom_gland", 2),
                ],
                crafting_time=3.0
            ),

            # TIER 3: MITHRIL & FROST STEEL
            Recipe(
                id="recipe_mithril_halberd",
                name="Mithril Poleaxe",
                result_item_id="mithril_halberd",
                result_count=1,
                required_station=CraftingStationType.FORGE,
                required_level=12,
                ingredients=[
                    RecipeIngredient("item_mithril_ore", 6),
                    RecipeIngredient("item_elder_wood", 4),
                    RecipeIngredient("item_frost_crystal", 2),
                ],
                crafting_time=6.0
            ),
            Recipe(
                id="recipe_glacial_aegis",
                name="Glacial Bulwark Shield",
                result_item_id="glacial_aegis",
                result_count=1,
                required_station=CraftingStationType.FORGE,
                required_level=14,
                ingredients=[
                    RecipeIngredient("item_mithril_ore", 8),
                    RecipeIngredient("item_frost_crystal", 5),
                    RecipeIngredient("item_refined_leather", 4),
                ],
                crafting_time=7.0
            ),

            # TIER 4: ASTRAL & CELESTIAL ALLOYS
            Recipe(
                id="recipe_astral_reaver",
                name="Astral Reaver Greatsword",
                result_item_id="astral_reaver",
                result_count=1,
                required_station=CraftingStationType.FORGE,
                required_level=25,
                ingredients=[
                    RecipeIngredient("item_astral_ingot", 8),
                    RecipeIngredient("item_cosmic_core", 2),
                    RecipeIngredient("item_celestial_dust", 10),
                ],
                crafting_time=12.0
            ),
        ]
