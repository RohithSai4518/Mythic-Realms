"""
Mythic Realms - Dialogue Conditional Logic
==========================================
Predicates evaluated at runtime to determine dialogue branch visibility.
"""

from abc import ABC, abstractmethod
from typing import Any


class DialogueCondition(ABC):
    """Base condition interface for dialogue choices."""
    @abstractmethod
    def evaluate(self, context: Any) -> bool:
        pass


class MinLevelCondition(DialogueCondition):
    def __init__(self, min_level: int):
        self.min_level = min_level

    def evaluate(self, context: Any) -> bool:
        if hasattr(context, "player") and hasattr(context.player, "progression"):
            return context.player.progression.level >= self.min_level
        return True


class QuestStageCondition(DialogueCondition):
    def __init__(self, quest_id: str, required_stage: int):
        self.quest_id = quest_id
        self.required_stage = required_stage

    def evaluate(self, context: Any) -> bool:
        if hasattr(context, "quest_log"):
            quest = context.quest_log.get_active_quest(self.quest_id)
            return quest is not None and quest.current_stage_index == self.required_stage
        return True


class HasItemCondition(DialogueCondition):
    def __init__(self, item_id: str, quantity: int = 1):
        self.item_id = item_id
        self.quantity = quantity

    def evaluate(self, context: Any) -> bool:
        if hasattr(context, "inventory"):
            return context.inventory.count_item(self.item_id) >= self.quantity
        return True
