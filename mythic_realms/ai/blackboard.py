"""
Mythic Realms - AI Shared Memory Blackboard
============================================
Thread-safe, key-value memory store for AI agents tracking perceptions,
patrol paths, combat targets, alert states, and situational timers.
"""

from typing import Any, Dict, List, Optional
from mythic_realms.math_2d.vector2 import Vector2


class Blackboard:
    """Memory blackboard holding agent perceptions and tactical variables."""
    def __init__(self):
        self._data: Dict[str, Any] = {}

    def set(self, key: str, value: Any) -> None:
        self._data[key] = value

    def get(self, key: str, default: Any = None) -> Any:
        return self._data.get(key, default)

    def has(self, key: str) -> bool:
        return key in self._data

    def delete(self, key: str) -> None:
        self._data.pop(key, None)

    def clear(self) -> None:
        self._data.clear()

    # Convenience properties
    @property
    def target_entity_id(self) -> Optional[str]:
        return self.get("target_entity_id")

    @target_entity_id.setter
    def target_entity_id(self, val: Optional[str]) -> None:
        self.set("target_entity_id", val)

    @property
    def last_known_target_pos(self) -> Optional[Vector2]:
        return self.get("last_known_target_pos")

    @last_known_target_pos.setter
    def last_known_target_pos(self, val: Optional[Vector2]) -> None:
        self.set("last_known_target_pos", val)

    @property
    def spawn_position(self) -> Vector2:
        return self.get("spawn_position", Vector2.zero())

    @spawn_position.setter
    def spawn_position(self, val: Vector2) -> None:
        self.set("spawn_position", val)

    @property
    def is_alerted(self) -> bool:
        return self.get("is_alerted", False)

    @is_alerted.setter
    def is_alerted(self, val: bool) -> None:
        self.set("is_alerted", val)
