"""
Mythic Realms - Quest Objectives & Criteria
===========================================
Defines verifiable player tasks (monster elimination, item gathering,
NPC dialogue, region exploration, boss defeats).
"""

from dataclasses import dataclass
from enum import Enum, auto


class ObjectiveType(str, Enum):
    KILL = "KILL"
    COLLECT = "COLLECT"
    TALK = "TALK"
    EXPLORE = "EXPLORE"
    CRAFT = "CRAFT"
    DEFEAT_BOSS = "DEFEAT_BOSS"


@dataclass
class QuestObjective:
    id: str
    description: str
    objective_type: ObjectiveType
    target_id: str
    target_count: int = 1
    current_count: int = 0

    @property
    def is_completed(self) -> bool:
        return self.current_count >= self.target_count

    def add_progress(self, amount: int = 1) -> bool:
        """Advance progress. Returns True if this progress completed the objective."""
        was_completed = self.is_completed
        self.current_count = min(self.target_count, self.current_count + amount)
        return not was_completed and self.is_completed
