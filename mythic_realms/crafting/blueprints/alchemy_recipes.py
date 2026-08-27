"""
Mythic Realms - Alchemy Laboratory & Enchanting Altar Recipes
=============================================================
Potion brewing, elixirs of power, elemental infusions, and gem refining.
"""

from typing import List

from mythic_realms.crafting.crafting_station import CraftingStationType
from mythic_realms.crafting.recipe import Recipe, RecipeIngredient


class AlchemyRecipes:
    @staticmethod
    def get_recipes() -> List[Recipe]:
        return [
            # Potions
            Recipe(
                id="recipe_major_healing_potion",
                name="Major Vitality Draught",
                result_item_id="major_healing_potion",
                result_count=2,
                required_station=CraftingStationType.ALCHEMY,
                required_level=4,
                ingredients=[
                    RecipeIngredient("item_kingsbloom", 3),
                    RecipeIngredient("item_pure_spring_water", 1),
                    RecipeIngredient("item_glass_vial", 2),
                ],
                crafting_time=1.5
            ),
            Recipe(
                id="recipe_major_mana_potion",
                name="Greater Arcane Elixir",
                result_item_id="major_mana_potion",
                result_count=2,
                required_station=CraftingStationType.ALCHEMY,
                required_level=4,
                ingredients=[
                    RecipeIngredient("item_starlight_lotus", 3),
                    RecipeIngredient("item_pure_spring_water", 1),
                    RecipeIngredient("item_glass_vial", 2),
                ],
                crafting_time=1.5
            ),
            Recipe(
                id="recipe_elixir_of_berserker",
                name="Draught of the Raging Bull",
                result_item_id="elixir_berserker",
                result_count=1,
                required_station=CraftingStationType.ALCHEMY,
                required_level=8,
                ingredients=[
                    RecipeIngredient("item_blood_mushroom", 4),
                    RecipeIngredient("item_fire_essence", 2),
                    RecipeIngredient("item_glass_vial", 1),
                ],
                crafting_time=2.5
            ),
            Recipe(
                id="recipe_invisibility_potion",
                name="Potion of Phasing Shadows",
                result_item_id="potion_invisibility",
                result_count=1,
                required_station=CraftingStationType.ALCHEMY,
                required_level=12,
                ingredients=[
                    RecipeIngredient("item_shadow_essence", 3),
                    RecipeIngredient("item_moonlit_moss", 5),
                    RecipeIngredient("item_glass_vial", 1),
                ],
                crafting_time=3.0
            ),
        ]


class EnchantingRecipes:
    @staticmethod
    def get_recipes() -> List[Recipe]:
        return [
            Recipe(
                id="recipe_enchant_flametongue",
                name="Rune of Molten Flame",
                result_item_id="rune_flametongue",
                result_count=1,
                required_station=CraftingStationType.ENCHANTING,
                required_level=6,
                ingredients=[
                    RecipeIngredient("item_fire_essence", 5),
                    RecipeIngredient("item_ruby", 1),
                    RecipeIngredient("item_blank_runestone", 1),
                ],
                crafting_time=5.0
            ),
            Recipe(
                id="recipe_enchant_frostguard",
                name="Rune of Glacial Ward",
                result_item_id="rune_frostguard",
                result_count=1,
                required_station=CraftingStationType.ENCHANTING,
                required_level=6,
                ingredients=[
                    RecipeIngredient("item_frost_crystal", 5),
                    RecipeIngredient("item_sapphire", 1),
                    RecipeIngredient("item_blank_runestone", 1),
                ],
                crafting_time=5.0
            ),
            Recipe(
                id="recipe_enchant_cosmic_fury",
                name="Rune of Astral Convergence",
                result_item_id="rune_astral_fury",
                result_count=1,
                required_station=CraftingStationType.ENCHANTING,
                required_level=20,
                ingredients=[
                    RecipeIngredient("item_celestial_dust", 12),
                    RecipeIngredient("item_diamond", 2),
                    RecipeIngredient("item_cosmic_core", 1),
                    RecipeIngredient("item_blank_runestone", 1),
                ],
                crafting_time=10.0
            ),
        ]
