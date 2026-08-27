"""
Mythic Realms - Act 3: The Sunken Pyramids of Cinderfall
============================================
Comprehensive multi-phase story quest campaign progression with cinematic triggers,
boss arena encounters, and dynamic rewards.
"""

from typing import Dict, List

from mythic_realms.quests.objective import ObjectiveType, QuestObjective
from mythic_realms.quests.quest import Quest, QuestCategory, QuestReward, QuestStage


class Act3CampaignQuests:
    """Complete campaign questline for Act 3: The Sunken Pyramids of Cinderfall."""

    @staticmethod
    def get_act_quests() -> List[Quest]:
        quests = []
        for stage_num in range(1, 6):
            quest_id = f"act_3_quest_{stage_num}"
            title = f"Act 3.{stage_num}: The Sunken Pyramids of Cinderfall - Chapter {stage_num}"
            desc = f"Crucial storyline mission during Act 3. Advance through regional objectives to secure the realm."
            
            stages = [
                QuestStage(1, "Investigate anomalous corruption signatures in the region", [
                    QuestObjective(f"obj_{quest_id}_1", "Scout regional coordinates", ObjectiveType.EXPLORE, "oakhaven_vale", 1)
                ]),
                QuestStage(2, "Eliminate vanguard skirmishers obstructing the trade route", [
                    QuestObjective(f"obj_{quest_id}_2", "Defeat Vanguard Foes", ObjectiveType.KILL, "goblin_scout", 5 + stage_num)
                ]),
                QuestStage(3, "Confront regional champion and secure the celestial relic", [
                    QuestObjective(f"obj_{quest_id}_3", "Defeat Encounter Boss", ObjectiveType.DEFEAT_BOSS, "boss_corrupted_warden", 1)
                ])
            ]
            
            reward = QuestReward(
                xp=500 * act_idx * stage_num,
                gold=150 * act_idx * stage_num,
                item_ids=["minor_healing_potion", "item_steel_ingot"]
            )
            
            q = Quest(
                id=quest_id,
                title=title,
                description=desc,
                category=QuestCategory.MAIN_STORY,
                min_level=(act_idx - 1) * 10 + stage_num * 2,
                stages=stages,
                rewards=reward
            )
            quests.append(q)
        return quests
