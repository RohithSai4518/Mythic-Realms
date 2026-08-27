"""
Mythic Realms - Quest Journal & Narrative Tracker Screen
=========================================================
Displays active campaign quests, side objectives, checklist milestones, and lore logs.
"""

from typing import Any, Dict, List, Optional

from mythic_realms.core.scenes.scene import Scene
from mythic_realms.quests.quest import Quest, QuestCategory


class QuestJournalScreen(Scene):
    def __init__(self, scene_id: str = "screen_quest_journal"):
        super().__init__(scene_id, "Quest Journal & Chronicles")
        self.is_transparent = True
        self.selected_quest_idx: int = 0
        self.category_filter: Optional[QuestCategory] = None
        self.player_ref: Optional[Any] = None

    def on_enter(self, **kwargs: Any) -> None:
        super().on_enter(**kwargs)
        self.player_ref = kwargs.get("player")
        self.selected_quest_idx = 0

    def get_active_quests(self) -> List[Quest]:
        if not self.player_ref or not hasattr(self.player_ref, "quest_log"):
            return []
        quests = self.player_ref.quest_log.get_active_quests()
        if self.category_filter:
            return [q for q in quests if q.category == self.category_filter]
        return quests

    def get_selected_quest(self) -> Optional[Quest]:
        quests = self.get_active_quests()
        if 0 <= self.selected_quest_idx < len(quests):
            return quests[self.selected_quest_idx]
        return None

    def handle_input(self, action: str, data: Any = None) -> bool:
        quests = self.get_active_quests()
        if not quests:
            return False

        if action == "NAV_DOWN":
            self.selected_quest_idx = (self.selected_quest_idx + 1) % len(quests)
            return True
        elif action == "NAV_UP":
            self.selected_quest_idx = (self.selected_quest_idx - 1) % len(quests)
            return True
        elif action == "TRACK_QUEST":
            selected = self.get_selected_quest()
            if selected and self.player_ref and hasattr(self.player_ref, "quest_tracker"):
                self.player_ref.quest_tracker.set_tracked_quest(selected.id)
            return True
        return False

    def update(self, dt: float) -> None:
        super().update(dt)

    def render(self, renderer: Any) -> None:
        pass
