"""
Mythic Realms - Master Recipe Database
======================================
Crafting blueprints for smithing, alchemy, woodworking, and astral enchantment.
"""

from typing import Dict, List, Optional

from mythic_realms.crafting.crafting_station import CraftingStationType
from mythic_realms.crafting.recipe import CraftingRecipe


class RecipeDatabase:
    """Catalogue of all crafting blueprints in Mythic Realms."""
    _recipes: Dict[str, CraftingRecipe] = {}

    @classmethod
    def get_recipe(cls, recipe_id: str) -> Optional[CraftingRecipe]:
        if not cls._recipes:
            cls._init_database()
        return cls._recipes.get(recipe_id)

    @classmethod
    def get_all_recipes(cls) -> List[CraftingRecipe]:
        if not cls._recipes:
            cls._init_database()
        return list(cls._recipes.values())

    @classmethod
    def _init_database(cls) -> None:
        recipes = [
            # --- BLACKSMITH FORGE ---
            CraftingRecipe(
                id="recipe_iron_shortsword",
                name="Forged Iron Sword",
                station=CraftingStationType.BLACKSMITH_FORGE,
                required_level=1,
                ingredients={"item_iron_ore": 4},
                output_item_id="iron_shortsword",
                output_quantity=1,
                description="Smelt raw iron into a balanced shortsword."
            ),
            CraftingRecipe(
                id="recipe_iron_plate_armor",
                name="Iron Plate Armor",
                station=CraftingStationType.BLACKSMITH_FORGE,
                required_level=3,
                ingredients={"item_iron_ore": 8},
                output_item_id="iron_plate_armor",
                output_quantity=1,
                description="Hammer sturdy iron bars into protective chest armor."
            ),
            CraftingRecipe(
                id="recipe_steel_shield",
                name="Reinforced Steel Shield",
                station=CraftingStationType.BLACKSMITH_FORGE,
                required_level=2,
                ingredients={"item_iron_ore": 5},
                output_item_id="steel_shield",
                output_quantity=1,
                description="Forge a heavy shield capable of blocking enemy blows."
            ),

            # --- ALCHEMY LAB ---
            CraftingRecipe(
                id="recipe_minor_healing",
                name="Minor Healing Draught",
                station=CraftingStationType.ALCHEMY_LAB,
                required_level=1,
                ingredients={"item_moonlit_moss": 2},
                output_item_id="minor_healing_potion",
                output_quantity=2,
                description="Distill fresh swamp moss into two healing potions."
            ),
            CraftingRecipe(
                id="recipe_major_healing",
                name="Major Healing Potion",
                station=CraftingStationType.ALCHEMY_LAB,
                required_level=5,
                ingredients={"item_moonlit_moss": 4, "item_astral_shard": 1},
                output_item_id="major_healing_potion",
                output_quantity=1,
                description="Infuse moss with astral shards to create a potent restorative elixir."
            ),

            # --- ENCHANTING ALTAR ---
            CraftingRecipe(
                id="recipe_flame_tongue",
                name="Flame Tongue Blade",
                station=CraftingStationType.ENCHANTING_ALTAR,
                required_level=8,
                ingredients={"iron_shortsword": 1, "item_astral_shard": 2},
                output_item_id="flame_tongue_blade",
                output_quantity=1,
                description="Imbue a steel sword with primordial flame essence."
            ),
            CraftingRecipe(
                id="recipe_astral_reaver",
                name="Astral Reaver",
                station=CraftingStationType.ENCHANTING_ALTAR,
                required_level=15,
                ingredients={"iron_shortsword": 1, "item_astral_shard": 5},
                output_item_id="astral_reaver",
                output_quantity=1,
                description="Channel celestial energy to craft the legendary Astral Reaver."
            ),
        ]

        for r in recipes:
            cls._recipes[r.id] = r
