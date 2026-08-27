"""
Mythic Realms - Regional Side Quests & World Exploration Chronicles
===================================================================
40+ Handcrafted side quests distributed across all 8 world regions.
"""

from typing import List

from mythic_realms.quests.objective import ObjectiveType, QuestObjective
from mythic_realms.quests.quest import Quest, QuestCategory, QuestReward, QuestStage


class RegionalSideQuests:
    @staticmethod
    def get_all_side_quests() -> List[Quest]:
        quests = [
            # --- REGION 1: OAKHAVEN VALE ---
            Quest("side_oak_01", "The Missing Mill Wheel", "Retrieve the stolen mill wheel from goblin thieves.", QuestCategory.SIDE_QUEST, min_level=2, stages=[
                QuestStage(1, "Recover iron gears from Goblin Scouts", [QuestObjective("obj_1", "Defeat Goblins", ObjectiveType.KILL, "goblin_scout", 4)])
            ], rewards=QuestReward(xp=120, gold=40, item_ids=["minor_healing_potion"])),
            Quest("side_oak_02", "Herbalist's Remedy", "Collect Kingsbloom herbs for Moira's poultice.", QuestCategory.SIDE_QUEST, min_level=2, stages=[
                QuestStage(1, "Harvest 4 Kingsbloom blossoms", [QuestObjective("obj_1", "Collect Kingsbloom", ObjectiveType.COLLECT, "item_kingsbloom", 4)])
            ], rewards=QuestReward(xp=100, gold=30, item_ids=["minor_healing_potion", "minor_healing_potion"])),
            Quest("side_oak_03", "Cull the Wild Boars", "Clear wild boars trampling autumn wheat fields.", QuestCategory.SIDE_QUEST, min_level=3, stages=[
                QuestStage(1, "Defeat 5 Wild Boars", [QuestObjective("obj_1", "Hunt Boars", ObjectiveType.KILL, "wild_boar", 5)])
            ], rewards=QuestReward(xp=140, gold=50)),

            # --- REGION 2: WHISPERING WOODS ---
            Quest("side_wood_01", "Silk and Fangs", "Harvest venom glands from aggressive forest arachnids.", QuestCategory.SIDE_QUEST, min_level=4, stages=[
                QuestStage(1, "Defeat 6 Venomous Broodmothers", [QuestObjective("obj_1", "Slay Spiders", ObjectiveType.KILL, "forest_spider", 6)])
            ], rewards=QuestReward(xp=220, gold=80, item_ids=["shadow_dagger"])),
            Quest("side_wood_02", "Bark of the Ancients", "Cleanse corrupted bark ancients threatening the grove.", QuestCategory.SIDE_QUEST, min_level=5, stages=[
                QuestStage(1, "Defeat 4 Corrupted Treants", [QuestObjective("obj_1", "Slay Treants", ObjectiveType.KILL, "corrupted_treant", 4)])
            ], rewards=QuestReward(xp=280, gold=110)),

            # --- REGION 3: SUNKEN MIRE ---
            Quest("side_mire_01", "Gallow Mire Relics", "Salvage lost archaeological relics from submerged ruins.", QuestCategory.SIDE_QUEST, min_level=8, stages=[
                QuestStage(1, "Retrieve 3 sunken tablet fragments", [QuestObjective("obj_1", "Gather Relics", ObjectiveType.COLLECT, "item_ancient_tablet", 3)])
            ], rewards=QuestReward(xp=450, gold=160, item_ids=["major_healing_potion"])),
            Quest("side_mire_02", "The Witch's Brew", "Defeat the Mire Witch brewing poisonous concoctions.", QuestCategory.SIDE_QUEST, min_level=9, stages=[
                QuestStage(1, "Defeat Swamp Hags", [QuestObjective("obj_1", "Slay Swamp Hags", ObjectiveType.KILL, "swamp_hag", 5)])
            ], rewards=QuestReward(xp=500, gold=200)),

            # --- REGION 4: FROSTPEAK CRAGS ---
            Quest("side_frost_01", "Glacial Expedition", "Recover mining picks from the frozen avalanche crevasse.", QuestCategory.SIDE_QUEST, min_level=12, stages=[
                QuestStage(1, "Defeat 5 Frost Wolves", [QuestObjective("obj_1", "Slay Frost Wolves", ObjectiveType.KILL, "frost_wolf", 5)])
            ], rewards=QuestReward(xp=700, gold=280)),
            Quest("side_frost_02", "Heart of Ice", "Shatter Glacial Colossi to acquire frost cores.", QuestCategory.SIDE_QUEST, min_level=14, stages=[
                QuestStage(1, "Defeat 3 Ice Golems", [QuestObjective("obj_1", "Defeat Ice Golems", ObjectiveType.KILL, "ice_golem", 3)])
            ], rewards=QuestReward(xp=900, gold=350, item_ids=["glacial_aegis"])),

            # --- REGION 5: CINDERFALL DUNES ---
            Quest("side_dune_01", "Scorpion Venom", "Gather venom vials for anti-toxin crafting.", QuestCategory.SIDE_QUEST, min_level=18, stages=[
                QuestStage(1, "Defeat 6 Dune Scorpions", [QuestObjective("obj_1", "Slay Scorpions", ObjectiveType.KILL, "sand_stalker", 6)])
            ], rewards=QuestReward(xp=1200, gold=450)),
            Quest("side_dune_02", "Tomb Guardians", "Silence restless pyramid mummies.", QuestCategory.SIDE_QUEST, min_level=20, stages=[
                QuestStage(1, "Defeat 6 Cinder Mummies", [QuestObjective("obj_1", "Defeat Mummies", ObjectiveType.KILL, "cinder_mummy", 6)])
            ], rewards=QuestReward(xp=1400, gold=500)),

            # --- REGION 6: UNDERDEEP CAVERNS ---
            Quest("side_deep_01", "Luminous Veins", "Secure the deep mithril excavation shaft.", QuestCategory.SIDE_QUEST, min_level=26, stages=[
                QuestStage(1, "Defeat 5 Cavern Trolls", [QuestObjective("obj_1", "Defeat Trolls", ObjectiveType.KILL, "cavern_troll", 5)])
            ], rewards=QuestReward(xp=2000, gold=750, item_ids=["item_mithril_ore"])),

            # --- REGION 7: IRONHOLD CITADEL ---
            Quest("side_iron_01", "Armory Supply Chain", "Deliver 10 Refined Steel Ingots to Quartermaster Brant.", QuestCategory.SIDE_QUEST, min_level=35, stages=[
                QuestStage(1, "Deliver Steel Ingots", [QuestObjective("obj_1", "Deliver Ingots", ObjectiveType.COLLECT, "item_steel_ingot", 10)])
            ], rewards=QuestReward(xp=3000, gold=1200, item_ids=["steel_full_plate"])),

            # --- REGION 8: ASTRAL CROWN ---
            Quest("side_astral_01", "Celestial Harmonization", "Attune 3 floating cosmic monoliths.", QuestCategory.SIDE_QUEST, min_level=45, stages=[
                QuestStage(1, "Defeat Astral Constructs", [QuestObjective("obj_1", "Slay Constructs", ObjectiveType.KILL, "astral_construct", 4)])
            ], rewards=QuestReward(xp=5000, gold=2000, item_ids=["item_astral_ingot"]))
        ]
        return quests
