"""
Mythic Realms - Sanctum of the Astral Crown Master Quest Encyclopedia
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional
from mythic_realms.quests.objective import ObjectiveType, QuestObjective
from mythic_realms.quests.quest import Quest, QuestCategory, QuestReward, QuestStage


class AstralQuestRepository:
    """Full quest database for Sanctum of the Astral Crown."""
    @staticmethod
    def get_quests() -> List[Quest]:
        return [
            Quest(
                id="astral_quest_01",
                title="Sanctum of the Astral Crown Adventure #1: The Lost Relic of Sector 1",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=1,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 1", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 4)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=140, gold=45, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_02",
                title="Sanctum of the Astral Crown Adventure #2: The Lost Relic of Sector 2",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=2,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 2", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 5)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=180, gold=60, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_03",
                title="Sanctum of the Astral Crown Adventure #3: The Lost Relic of Sector 3",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=3,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 3", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 6)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=220, gold=75, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_04",
                title="Sanctum of the Astral Crown Adventure #4: The Lost Relic of Sector 4",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=4,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 4", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 7)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=260, gold=90, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_05",
                title="Sanctum of the Astral Crown Adventure #5: The Lost Relic of Sector 5",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=5,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 5", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 3)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=300, gold=105, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_06",
                title="Sanctum of the Astral Crown Adventure #6: The Lost Relic of Sector 6",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=6,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 6", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 4)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=340, gold=120, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_07",
                title="Sanctum of the Astral Crown Adventure #7: The Lost Relic of Sector 7",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=7,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 7", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 5)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=380, gold=135, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_08",
                title="Sanctum of the Astral Crown Adventure #8: The Lost Relic of Sector 8",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=8,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 8", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 6)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=420, gold=150, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_09",
                title="Sanctum of the Astral Crown Adventure #9: The Lost Relic of Sector 9",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=9,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 9", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 7)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=460, gold=165, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_10",
                title="Sanctum of the Astral Crown Adventure #10: The Lost Relic of Sector 10",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=10,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 10", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 3)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=500, gold=180, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_11",
                title="Sanctum of the Astral Crown Adventure #11: The Lost Relic of Sector 11",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=11,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 11", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 4)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=540, gold=195, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_12",
                title="Sanctum of the Astral Crown Adventure #12: The Lost Relic of Sector 12",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=12,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 12", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 5)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=580, gold=210, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_13",
                title="Sanctum of the Astral Crown Adventure #13: The Lost Relic of Sector 13",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=13,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 13", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 6)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=620, gold=225, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_14",
                title="Sanctum of the Astral Crown Adventure #14: The Lost Relic of Sector 14",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=14,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 14", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 7)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=660, gold=240, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_15",
                title="Sanctum of the Astral Crown Adventure #15: The Lost Relic of Sector 15",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=15,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 15", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 3)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=700, gold=255, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_16",
                title="Sanctum of the Astral Crown Adventure #16: The Lost Relic of Sector 16",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=16,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 16", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 4)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=740, gold=270, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_17",
                title="Sanctum of the Astral Crown Adventure #17: The Lost Relic of Sector 17",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=17,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 17", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 5)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=780, gold=285, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_18",
                title="Sanctum of the Astral Crown Adventure #18: The Lost Relic of Sector 18",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=18,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 18", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 6)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=820, gold=300, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_19",
                title="Sanctum of the Astral Crown Adventure #19: The Lost Relic of Sector 19",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=19,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 19", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 7)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=860, gold=315, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_20",
                title="Sanctum of the Astral Crown Adventure #20: The Lost Relic of Sector 20",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=20,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 20", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 3)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=900, gold=330, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_21",
                title="Sanctum of the Astral Crown Adventure #21: The Lost Relic of Sector 21",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=21,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 21", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 4)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=940, gold=345, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_22",
                title="Sanctum of the Astral Crown Adventure #22: The Lost Relic of Sector 22",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=22,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 22", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 5)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=980, gold=360, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_23",
                title="Sanctum of the Astral Crown Adventure #23: The Lost Relic of Sector 23",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=23,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 23", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 6)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=1020, gold=375, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_24",
                title="Sanctum of the Astral Crown Adventure #24: The Lost Relic of Sector 24",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=24,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 24", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 7)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=1060, gold=390, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_25",
                title="Sanctum of the Astral Crown Adventure #25: The Lost Relic of Sector 25",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=25,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 25", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 3)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=1100, gold=405, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_26",
                title="Sanctum of the Astral Crown Adventure #26: The Lost Relic of Sector 26",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=26,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 26", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 4)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=1140, gold=420, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_27",
                title="Sanctum of the Astral Crown Adventure #27: The Lost Relic of Sector 27",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=27,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 27", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 5)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=1180, gold=435, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_28",
                title="Sanctum of the Astral Crown Adventure #28: The Lost Relic of Sector 28",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=28,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 28", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 6)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=1220, gold=450, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_29",
                title="Sanctum of the Astral Crown Adventure #29: The Lost Relic of Sector 29",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=29,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 29", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 7)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=1260, gold=465, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_30",
                title="Sanctum of the Astral Crown Adventure #30: The Lost Relic of Sector 30",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=30,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 30", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 3)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=1300, gold=480, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_31",
                title="Sanctum of the Astral Crown Adventure #31: The Lost Relic of Sector 31",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=31,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 31", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 4)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=1340, gold=495, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_32",
                title="Sanctum of the Astral Crown Adventure #32: The Lost Relic of Sector 32",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=32,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 32", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 5)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=1380, gold=510, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_33",
                title="Sanctum of the Astral Crown Adventure #33: The Lost Relic of Sector 33",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=33,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 33", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 6)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=1420, gold=525, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_34",
                title="Sanctum of the Astral Crown Adventure #34: The Lost Relic of Sector 34",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=34,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 34", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 7)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=1460, gold=540, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
            Quest(
                id="astral_quest_35",
                title="Sanctum of the Astral Crown Adventure #35: The Lost Relic of Sector 35",
                description="Venture into the depths of Sanctum of the Astral Crown to recover ancestral relics and protect settlers.",
                category=QuestCategory.SIDE_QUEST,
                min_level=35,
                stages=[
                    QuestStage(1, "Investigate the northern perimeter of Sanctum of the Astral Crown", [
                        QuestObjective("obj_1", "Explore Sector 35", ObjectiveType.EXPLORE, "astral_vale", 1)
                    ]),
                    QuestStage(2, "Eliminate hostile scouts threatening trade", [
                        QuestObjective("obj_2", "Defeat Skirmishers", ObjectiveType.KILL, "goblin_scout", 3)
                    ]),
                    QuestStage(3, "Retrieve the lost artifact chest", [
                        QuestObjective("obj_3", "Collect Ancient Relic", ObjectiveType.COLLECT, "item_ancient_tablet", 1)
                    ]),
                ],
                rewards=QuestReward(xp=1500, gold=555, item_ids=["minor_healing_potion", "item_iron_ore"]),
            ),
        ]
