"""
Mythic Realms - Bounty Hunting Board & Monster Contracts
=========================================================
Repeatable monster hunting and outlaw assassination contracts.
"""

from typing import List

from mythic_realms.quests.objective import ObjectiveType, QuestObjective
from mythic_realms.quests.quest import Quest, QuestCategory, QuestReward, QuestStage


class BountyContracts:
    @staticmethod
    def get_bounties() -> List[Quest]:
        return [
            Quest("bounty_01_goblin_warlord", "Bounty: Grimjaw the Pillager", "Eliminate the notorious Goblin Marauder Leader.", QuestCategory.BOUNTY, min_level=3, stages=[
                QuestStage(1, "Track and defeat Goblin Scouts in farmsteads", [QuestObjective("obj_1", "Hunt Scouts", ObjectiveType.KILL, "goblin_scout", 8)])
            ], rewards=QuestReward(xp=200, gold=80)),

            Quest("bounty_02_spider_queen", "Bounty: Widowmaker Queen", "Exterminate the giant broodmother in Whispering Woods.", QuestCategory.BOUNTY, min_level=6, stages=[
                QuestStage(1, "Slay Venomous Broodmothers", [QuestObjective("obj_1", "Slay Broodmothers", ObjectiveType.KILL, "forest_spider", 8)])
            ], rewards=QuestReward(xp=350, gold=150)),

            Quest("bounty_03_mire_terror", "Bounty: Bog Behemoth", "Eliminate the ancient mire lurker consuming fishermen.", QuestCategory.BOUNTY, min_level=10, stages=[
                QuestStage(1, "Hunt Bog Lurkers in the Sunken Mire", [QuestObjective("obj_1", "Slay Lurkers", ObjectiveType.KILL, "bog_lurker", 8)])
            ], rewards=QuestReward(xp=600, gold=250)),

            Quest("bounty_04_frost_alpha", "Bounty: Direfang Alpha", "Slay the pack leader terrorizing Frostpeak mountain passes.", QuestCategory.BOUNTY, min_level=15, stages=[
                QuestStage(1, "Slay Frostpeak Alpha Wolves", [QuestObjective("obj_1", "Hunt Wolves", ObjectiveType.KILL, "frost_wolf", 10)])
            ], rewards=QuestReward(xp=1000, gold=400)),

            Quest("bounty_05_dread_knight", "Bounty: The Iron Traitor", "Defeat a rogue Dread Knight Champion operating out of Ironhold.", QuestCategory.BOUNTY, min_level=40, stages=[
                QuestStage(1, "Defeat Dread Knight Champions", [QuestObjective("obj_1", "Slay Dread Knights", ObjectiveType.KILL, "dread_knight", 5)])
            ], rewards=QuestReward(xp=4000, gold=1800)),
        ]
