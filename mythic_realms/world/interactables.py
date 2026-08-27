"""
Mythic Realms - Interactive World Objects
=========================================
Treasure chests, ancient shrines, campfires, waystones, doors, and levers.
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Callable, List, Optional

from mythic_realms.entities.character import Character
from mythic_realms.entities.entity import Entity
from mythic_realms.math_2d.vector2 import Vector2


class InteractableType(str, Enum):
    CHEST = "CHEST"
    SHRINE = "SHRINE"
    CAMPFIRE = "CAMPFIRE"
    WAYSTONE = "WAYSTONE"
    DOOR = "DOOR"
    RESOURCE_NODE = "RESOURCE_NODE"


@dataclass(eq=False)
class Interactable(Entity):
    interactable_type: InteractableType = InteractableType.CHEST
    prompt_message: str = "Press E to interact"
    interaction_radius: float = 48.0
    is_used: bool = False
    loot_table_id: Optional[str] = None
    gold_contents: int = 0
    on_interact_fn: Optional[Callable[[Character], str]] = None

    def __post_init__(self):
        self.add_tag("interactable")

    def can_interact(self, user: Character) -> bool:
        if self.is_used and self.interactable_type in (InteractableType.CHEST, InteractableType.SHRINE):
            return False
        dist = (user.transform.position - self.transform.position).length()
        return dist <= self.interaction_radius

    def interact(self, user: Character) -> str:
        """Execute interaction and return feedback message."""
        if not self.can_interact(user):
            return "Cannot interact."

        if self.on_interact_fn:
            return self.on_interact_fn(user)

        if self.interactable_type == InteractableType.CHEST:
            self.is_used = True
            msg = f"Opened chest! Found {self.gold_contents} gold."
            return msg

        elif self.interactable_type == InteractableType.CAMPFIRE:
            user.stats.heal(user.stats.get_stat(user.stats.base_stats.get(None, 100))) # type: ignore
            user.stats.current_health = user.stats.get_stat(user.stats.base_stats.get(None, 100)) # type: ignore
            return "Rested by the campfire. Health fully restored."

        return "Interacted."
