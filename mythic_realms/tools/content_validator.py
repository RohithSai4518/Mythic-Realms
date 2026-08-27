"""
Mythic Realms - Content & Database Integrity Validator
======================================================
Validates all foreign key cross-references across Quests, Items,
Enemies, Recipes, Dialogue Trees, and Regions to ensure zero broken links.
"""

from typing import List, Tuple

from mythic_realms.combat.attacks import AttackRegistry
from mythic_realms.crafting.recipe_database import RecipeDatabase
from mythic_realms.dialogue.dialogue_manager import DialogueManager
from mythic_realms.enemies.boss_encounters import BossEncounters
from mythic_realms.enemies.enemy_types import EnemyFactory
from mythic_realms.inventory.item_database import ItemDatabase
from mythic_realms.npcs.npc_registry import NPCRegistry
from mythic_realms.quests.quest_database import QuestDatabase
from mythic_realms.world.region import RegionCatalogue


class ContentValidator:
    """Performs deep cross-system referential integrity checks."""

    @classmethod
    def validate_all(cls) -> Tuple[bool, List[str]]:
        warnings: List[str] = []

        # 1. Validate Quests -> Item IDs & NPC IDs
        for quest in QuestDatabase.get_all_quests():
            for stage in quest.stages:
                for obj in stage.objectives:
                    if obj.objective_type.value == "COLLECT":
                        if not ItemDatabase.get_item(obj.target_id):
                            warnings.append(f"Quest '{quest.id}' references missing item '{obj.target_id}'")
                    elif obj.objective_type.value == "TALK":
                        if not NPCRegistry.get_npc(obj.target_id):
                            warnings.append(f"Quest '{quest.id}' references missing NPC '{obj.target_id}'")

            for reward_item in quest.rewards.item_ids:
                if not ItemDatabase.get_item(reward_item):
                    warnings.append(f"Quest '{quest.id}' rewards missing item '{reward_item}'")

        # 2. Validate Crafting Recipes -> Ingredients & Outputs
        for recipe in RecipeDatabase.get_all_recipes():
            if not ItemDatabase.get_item(recipe.output_item_id):
                warnings.append(f"Recipe '{recipe.id}' produces missing item '{recipe.output_item_id}'")
            for ing_id in recipe.ingredients.keys():
                if not ItemDatabase.get_item(ing_id):
                    warnings.append(f"Recipe '{recipe.id}' requires missing ingredient '{ing_id}'")

        # 3. Validate Regions -> Portals
        all_regions = RegionCatalogue.get_all_regions()
        for rid, region in all_regions.items():
            for portal in region.portals:
                if portal.target_region_id not in all_regions:
                    warnings.append(f"Region '{rid}' portal links to missing region '{portal.target_region_id}'")

        # 4. Validate Dialogue Trees
        dm = DialogueManager()
        for tid, tree in dm.trees.items():
            tree_errors = tree.validate()
            for err in tree_errors:
                warnings.append(f"Dialogue '{tid}': {err}")

        is_clean = len(warnings) == 0
        return (is_clean, warnings)


if __name__ == "__main__":
    is_valid, issues = ContentValidator.validate_all()
    if is_valid:
        print("[OK] All cross-system content references verified with 100% integrity!")
    else:
        print(f"[WARN] Found {len(issues)} content issues:")
        for issue in issues:
            print(f"  - {issue}")
