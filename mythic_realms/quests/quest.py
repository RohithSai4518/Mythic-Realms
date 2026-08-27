"""
Mythic Realms - Multi-Stage Quest Structure
===========================================
Defines quests with sequential stages, objective checklists, and rewards.
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Dict, List, Optional

from mythic_realms.quests.objective import QuestObjective


class QuestCategory(str, Enum):
    MAIN_STORY = "MAIN_STORY"
    SIDE_QUEST = "SIDE_QUEST"
    FACTION = "FACTION"
    BOUNTY = "BOUNTY"


@dataclass
class QuestStage:
    stage_index: int
    stage_description: str
    objectives: List[QuestObjective] = field(default_factory=list)

    @property
    def is_completed(self) -> bool:
        return all(obj.is_completed for obj in self.objectives)


@dataclass
class QuestReward:
    xp: int = 50
    gold: int = 20
    item_ids: List[str] = field(default_factory=list)
    reputation_faction: Optional[str] = None
    reputation_amount: int = 0


@dataclass
class Quest:
    id: str
    title: str
    description: str
    category: QuestCategory
    min_level: int = 1
    stages: List[QuestStage] = field(default_factory=list)
    current_stage_index: int = 0
    rewards: QuestReward = field(default_factory=QuestReward)
    prerequisite_quest_ids: List[str] = field(default_factory=list)
    is_completed: bool = False
    is_failed: bool = False

    @property
    def current_stage(self) -> Optional[QuestStage]:
        if 0 <= self.current_stage_index < len(self.stages):
            return self.stages[self.current_stage_index]
        return None

    def advance_stage(self) -> bool:
        """Advance to next stage if current stage objectives are complete. Returns True if quest finished."""
        if not self.current_stage or not self.current_stage.is_completed:
            return False

        self.current_stage_index += 1
        if self.current_stage_index >= len(self.stages):
            self.is_completed = True
            return True
        return False
