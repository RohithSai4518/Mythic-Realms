"""
Mythic Realms - Decoupled Event Dispatcher & Message Bus
========================================================
High-performance Publish-Subscribe event system allowing independent
subsystems to communicate through typed signals with prioritized listeners.
"""

from collections import defaultdict
from dataclasses import dataclass, field
from enum import Enum, auto
import time
from typing import Any, Callable, Dict, List, Optional, Type


class EventPriority(int, Enum):
    MONITOR = 0     # Read-only observation, runs last
    LOW = 25
    NORMAL = 50
    HIGH = 75
    CRITICAL = 100  # Runs first, can intercept/cancel


@dataclass
class Event:
    """Base event containing timestamp, sender, and cancellation state."""
    name: str = "BaseEvent"
    timestamp: float = field(default_factory=time.time)
    sender: Optional[Any] = None
    cancelled: bool = False

    def cancel(self) -> None:
        """Mark event as cancelled (for cancellable event types)."""
        self.cancelled = True


# Specific Core Events
@dataclass
class GameTickEvent(Event):
    delta_time: float = 0.016667
    tick_count: int = 0
    name: str = "GameTickEvent"


@dataclass
class StateChangeEvent(Event):
    from_state: str = ""
    to_state: str = ""
    name: str = "StateChangeEvent"


@dataclass
class EntitySpawnedEvent(Event):
    entity_id: str = ""
    entity_type: str = ""
    position: Any = None
    name: str = "EntitySpawnedEvent"


@dataclass
class EntityDiedEvent(Event):
    entity_id: str = ""
    killer_id: Optional[str] = None
    name: str = "EntityDiedEvent"


@dataclass
class CombatDamageEvent(Event):
    attacker_id: str = ""
    target_id: str = ""
    damage_amount: float = 0.0
    damage_type: str = "Physical"
    is_critical: bool = False
    is_blocked: bool = False
    name: str = "CombatDamageEvent"


@dataclass
class QuestUpdatedEvent(Event):
    quest_id: str = ""
    stage_index: int = 0
    objective_id: str = ""
    is_completed: bool = False
    name: str = "QuestUpdatedEvent"


@dataclass
class DialogueChoiceEvent(Event):
    dialogue_id: str = ""
    node_id: str = ""
    choice_index: int = 0
    name: str = "DialogueChoiceEvent"


@dataclass
class ItemCollectedEvent(Event):
    item_id: str = ""
    quantity: int = 1
    collector_id: str = "player"
    name: str = "ItemCollectedEvent"


@dataclass
class RegionEnteredEvent(Event):
    region_id: str = ""
    previous_region_id: Optional[str] = None
    name: str = "RegionEnteredEvent"


@dataclass
class SaveGameEvent(Event):
    slot_id: int = 1
    save_path: str = ""
    success: bool = True
    name: str = "SaveGameEvent"


@dataclass
class _EventListenerRegistration:
    callback: Callable[[Any], None]
    priority: int
    listener_id: str


class EventBus:
    """Central event broker for typed and string-keyed game events."""
    _instance: Optional["EventBus"] = None

    def __init__(self):
        self._listeners: Dict[Any, List[_EventListenerRegistration]] = defaultdict(list)
        self._history: List[Event] = []
        self._max_history: int = 500
        self._is_dispatching: bool = False

    @classmethod
    def get_instance(cls) -> "EventBus":
        if cls._instance is None:
            cls._instance = EventBus()
        return cls._instance

    @classmethod
    def reset_instance(cls) -> None:
        """Reset the singleton instance (useful for clean test isolation)."""
        cls._instance = EventBus()

    def subscribe(
        self,
        event_type: Type[Event] | str,
        callback: Callable[[Any], None],
        priority: EventPriority | int = EventPriority.NORMAL,
        listener_id: str = ""
    ) -> None:
        """Register a callback for an event type with priority ordering."""
        prio_val = priority.value if isinstance(priority, EventPriority) else int(priority)
        reg = _EventListenerRegistration(callback=callback, priority=prio_val, listener_id=listener_id)
        
        lst = self._listeners[event_type]
        lst.append(reg)
        # Sort descending so high priority listeners execute first
        lst.sort(key=lambda r: r.priority, reverse=True)

    def unsubscribe(self, event_type: Type[Event] | str, callback: Callable[[Any], None]) -> bool:
        """Remove a listener callback for an event type."""
        if event_type in self._listeners:
            initial_len = len(self._listeners[event_type])
            self._listeners[event_type] = [
                reg for reg in self._listeners[event_type] if reg.callback != callback
            ]
            return len(self._listeners[event_type]) < initial_len
        return False

    def unsubscribe_by_id(self, listener_id: str) -> int:
        """Remove all subscriptions associated with a listener ID."""
        count = 0
        for evt_type in list(self._listeners.keys()):
            before = len(self._listeners[evt_type])
            self._listeners[evt_type] = [
                reg for reg in self._listeners[evt_type] if reg.listener_id != listener_id
            ]
            count += (before - len(self._listeners[evt_type]))
        return count

    def dispatch(self, event: Event) -> None:
        """Synchronously deliver event to all matching listeners in priority order."""
        if len(self._history) >= self._max_history:
            self._history.pop(0)
        self._history.append(event)

        # 1. Listeners registered by exact class type
        cls_type = type(event)
        if cls_type in self._listeners:
            for reg in list(self._listeners[cls_type]):
                if event.cancelled:
                    break
                try:
                    reg.callback(event)
                except Exception as e:
                    from mythic_realms.core.logger import log_error, LogChannel
                    log_error(LogChannel.CORE, f"Error in event listener {reg.listener_id}: {e}")

        # 2. Listeners registered by event name string
        if event.name in self._listeners:
            for reg in list(self._listeners[event.name]):
                if event.cancelled:
                    break
                try:
                    reg.callback(event)
                except Exception as e:
                    from mythic_realms.core.logger import log_error, LogChannel
                    log_error(LogChannel.CORE, f"Error in named event listener {reg.listener_id}: {e}")

    def clear(self) -> None:
        """Clear all event listeners and history."""
        self._listeners.clear()
        self._history.clear()

    @property
    def history(self) -> List[Event]:
        return list(self._history)
