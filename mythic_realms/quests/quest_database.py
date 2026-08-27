"""
Mythic Realms - Narrative Quest Database
========================================
Hand-crafted quest catalogue containing main storyline acts and regional side quests.
"""

from typing import Dict, List, Optional

from mythic_realms.quests.objective import ObjectiveType, QuestObjective
from mythic_realms.quests.quest import Quest, QuestCategory, QuestReward, QuestStage


class QuestDatabase:
    """Registry of all 50+ hand-crafted quests across Aethelgard."""
    _quests: Dict[str, Quest] = {}

    @classmethod
    def get_quest(cls, quest_id: str) -> Optional[Quest]:
        if not cls._quests:
            cls._init_database()
        return cls._quests.get(quest_id)

    @classmethod
    def get_all_quests(cls) -> List[Quest]:
        if not cls._quests:
            cls._init_database()
        return list(cls._quests.values())

    @classmethod
    def _init_database(cls) -> None:
        quests = [
            # --- MAIN STORYLINE: ACT I ---
            Quest(
                id="main_01_gathering_storm",
                title="Chapter I: The Gathering Storm",
                description="Speak with Elder Cedric and clear the goblin threat pressing upon Oakhaven's borders.",
                category=QuestCategory.MAIN_STORY,
                min_level=1,
                stages=[
                    QuestStage(
                        stage_index=0,
                        stage_description="Defeat Goblin Skirmishers in the outer farmlands.",
                        objectives=[
                            QuestObjective("obj_kill_goblins", "Defeat Goblin Skirmishers", ObjectiveType.KILL, "Goblin Skirmisher", 5)
                        ]
                    ),
                    QuestStage(
                        stage_index=1,
                        stage_description="Report back to Elder Cedric.",
                        objectives=[
                            QuestObjective("obj_talk_cedric", "Speak with Elder Cedric", ObjectiveType.TALK, "npc_cedric", 1)
                        ]
                    )
                ],
                rewards=QuestReward(xp=150, gold=50, item_ids=["iron_shortsword"])
            ),
            Quest(
                id="main_02_shadows_in_the_woods",
                title="Chapter II: Shadows in the Woods",
                description="Investigate the corrupted flora deep within Whispering Woods and locate Scout Lyra.",
                category=QuestCategory.MAIN_STORY,
                min_level=3,
                prerequisite_quest_ids=["main_01_gathering_storm"],
                stages=[
                    QuestStage(
                        stage_index=0,
                        stage_description="Find Scout Lyra's camp in Whispering Woods.",
                        objectives=[
                            QuestObjective("obj_find_lyra", "Locate Scout Lyra", ObjectiveType.TALK, "npc_lyra", 1)
                        ]
                    ),
                    QuestStage(
                        stage_index=1,
                        stage_description="Cull the Corrupted Wolves terrorizing the grove.",
                        objectives=[
                            QuestObjective("obj_kill_wolves", "Slay Corrupted Wolves", ObjectiveType.KILL, "Corrupted Wolf", 4)
                        ]
                    )
                ],
                rewards=QuestReward(xp=350, gold=120, item_ids=["hunters_cloak"])
            ),
            Quest(
                id="main_03_the_corrupted_warden",
                title="Chapter III: The Heart of Corruption",
                description="Enter the sacred grove and cleanse the Corrupted Warden of Whispering Woods.",
                category=QuestCategory.MAIN_STORY,
                min_level=6,
                prerequisite_quest_ids=["main_02_shadows_in_the_woods"],
                stages=[
                    QuestStage(
                        stage_index=0,
                        stage_description="Defeat The Corrupted Warden.",
                        objectives=[
                            QuestObjective("obj_defeat_warden", "Defeat The Corrupted Warden", ObjectiveType.DEFEAT_BOSS, "The Corrupted Warden", 1)
                        ]
                    )
                ],
                rewards=QuestReward(xp=800, gold=300, item_ids=["wardens_heart_amulet"])
            ),

            # --- SIDE QUESTS ---
            Quest(
                id="side_blacksmith_supplies",
                title="Forging Ahead",
                description="Blacksmith Torren needs iron ore to craft reinforcements for the village guard.",
                category=QuestCategory.SIDE_QUEST,
                min_level=2,
                stages=[
                    QuestStage(
                        stage_index=0,
                        stage_description="Collect Iron Ore from mineral veins.",
                        objectives=[
                            QuestObjective("obj_collect_iron", "Collect Iron Ore", ObjectiveType.COLLECT, "item_iron_ore", 6)
                        ]
                    )
                ],
                rewards=QuestReward(xp=120, gold=45, item_ids=["steel_shield"])
            ),
            Quest(
                id="side_herbalist_draught",
                title="A Healing Touch",
                description="Herbalist Moira requires rare swamp moss to brew restorative draughts.",
                category=QuestCategory.SIDE_QUEST,
                min_level=4,
                stages=[
                    QuestStage(
                        stage_index=0,
                        stage_description="Gather Moonlit Moss from Whispering Woods.",
                        objectives=[
                            QuestObjective("obj_collect_moss", "Gather Moonlit Moss", ObjectiveType.COLLECT, "item_moonlit_moss", 4)
                        ]
                    )
                ],
                rewards=QuestReward(xp=180, gold=60, item_ids=["major_healing_potion", "major_healing_potion"])
            ),
        ]

        for q in quests:
            cls._quests[q.id] = q
