"""
Mythic Realms - Player Quest Log
================================
Tracks active, completed, and failed quests for the player character.
"""

from typing import Dict, List, Optional

from mythic_realms.core.events import EventBus, QuestUpdatedEvent
from mythic_realms.quests.quest import Quest
from mythic_realms.quests.quest_database import QuestDatabase


class QuestLog:
    """Manages player quest tracking and completion records."""
    def __init__(self):
        self.active_quests: Dict[str, Quest] = {}
        self.completed_quests: Dict[str, Quest] = {}
        self.failed_quests: Dict[str, Quest] = {}
        self.tracked_quest_id: Optional[str] = None
        self.event_bus = EventBus.get_instance()

    def start_quest(self, quest_id: str) -> bool:
        """Accept a new quest if not already in log."""
        if quest_id in self.active_quests or quest_id in self.completed_quests:
            return False

        template = QuestDatabase.get_quest(quest_id)
        if not template:
            return False

        # Deep-copy quest instance for player log
        import copy
        quest_instance = copy.deepcopy(template)
        self.active_quests[quest_id] = quest_instance

        if not self.tracked_quest_id:
            self.tracked_quest_id = quest_id

        self.event_bus.dispatch(
            QuestUpdatedEvent(
                quest_id=quest_id,
                stage_index=0,
                is_completed=False
            )
        )
        return True

    def get_active_quest(self, quest_id: str) -> Optional[Quest]:
        return self.active_quests.get(quest_id)

    def complete_quest(self, quest_id: str) -> Optional[Quest]:
        if quest_id in self.active_quests:
            quest = self.active_quests.pop(quest_id)
            quest.is_completed = True
            self.completed_quests[quest_id] = quest

            if self.tracked_quest_id == quest_id:
                self.tracked_quest_id = next(iter(self.active_quests.keys()), None)

            self.event_bus.dispatch(
                QuestUpdatedEvent(
                    quest_id=quest_id,
                    stage_index=quest.current_stage_index,
                    is_completed=True
                )
            )
            return quest
        return None

    def get_all_active(self) -> List[Quest]:
        return list(self.active_quests.values())

    def get_all_completed(self) -> List[Quest]:
        return list(self.completed_quests.values())
