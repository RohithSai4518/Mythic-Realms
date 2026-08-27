"""
Mythic Realms - Event-Driven Quest Tracker
==========================================
Listens to global events (EntityDied, ItemCollected, RegionEntered)
and updates matching objectives across all active quests automatically.
"""

from mythic_realms.core.events import (
    CombatDamageEvent,
    EntityDiedEvent,
    EventBus,
    ItemCollectedEvent,
    RegionEnteredEvent,
)
from mythic_realms.quests.objective import ObjectiveType
from mythic_realms.quests.quest_log import QuestLog


class QuestTracker:
    """Synchronizes world actions with the player's quest journal."""
    def __init__(self, quest_log: QuestLog):
        self.quest_log = quest_log
        self.event_bus = EventBus.get_instance()
        self._subscribe_events()

    def _subscribe_events(self) -> None:
        self.event_bus.subscribe(EntityDiedEvent, self._on_entity_died, listener_id="quest_tracker_entity_died")
        self.event_bus.subscribe(ItemCollectedEvent, self._on_item_collected, listener_id="quest_tracker_item_collected")
        self.event_bus.subscribe(RegionEnteredEvent, self._on_region_entered, listener_id="quest_tracker_region_entered")

    def _on_entity_died(self, event: EntityDiedEvent) -> None:
        # Check all active quests for kill/boss objectives matching entity
        for quest in self.quest_log.get_all_active():
            stage = quest.current_stage
            if not stage:
                continue

            for obj in stage.objectives:
                if obj.objective_type in (ObjectiveType.KILL, ObjectiveType.DEFEAT_BOSS):
                    # Check if target name matches
                    if obj.target_id.lower() in event.entity_id.lower() or obj.target_id in event.entity_id:
                        obj.add_progress(1)

            if stage.is_completed:
                finished = quest.advance_stage()
                if finished:
                    self.quest_log.complete_quest(quest.id)

    def _on_item_collected(self, event: ItemCollectedEvent) -> None:
        for quest in self.quest_log.get_all_active():
            stage = quest.current_stage
            if not stage:
                continue

            for obj in stage.objectives:
                if obj.objective_type == ObjectiveType.COLLECT:
                    if obj.target_id == event.item_id:
                        obj.add_progress(event.quantity)

            if stage.is_completed:
                finished = quest.advance_stage()
                if finished:
                    self.quest_log.complete_quest(quest.id)

    def _on_region_entered(self, event: RegionEnteredEvent) -> None:
        for quest in self.quest_log.get_all_active():
            stage = quest.current_stage
            if not stage:
                continue

            for obj in stage.objectives:
                if obj.objective_type == ObjectiveType.EXPLORE:
                    if obj.target_id == event.region_id:
                        obj.add_progress(1)

            if stage.is_completed:
                finished = quest.advance_stage()
                if finished:
                    self.quest_log.complete_quest(quest.id)

    def talk_to_npc(self, npc_id: str) -> None:
        """Triggered when player speaks with an NPC."""
        for quest in self.quest_log.get_all_active():
            stage = quest.current_stage
            if not stage:
                continue

            for obj in stage.objectives:
                if obj.objective_type == ObjectiveType.TALK:
                    if obj.target_id == npc_id:
                        obj.add_progress(1)

            if stage.is_completed:
                finished = quest.advance_stage()
                if finished:
                    self.quest_log.complete_quest(quest.id)
