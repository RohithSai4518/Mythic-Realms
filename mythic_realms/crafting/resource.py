"""
Mythic Realms - Harvestable Resource Nodes
==========================================
Interactive world nodes (Mining Veins, Timber Trees, Herb Bushes)
yielding crafting reagents with respawn timers.
"""

from dataclasses import dataclass
import random
from typing import Optional, Tuple

from mythic_realms.entities.entity import Entity


@dataclass(eq=False)
class ResourceNode(Entity):
    resource_item_id: str = "item_iron_ore"
    yield_min: int = 1
    yield_max: int = 3
    respawn_seconds: float = 60.0
    current_respawn_timer: float = 0.0
    is_depleted: bool = False

    def __post_init__(self):
        self.add_tag("resource_node")

    def harvest(self) -> Tuple[str, int]:
        """Harvest resources from this node. Returns (item_id, quantity)."""
        if self.is_depleted:
            return (self.resource_item_id, 0)

        qty = random.randint(self.yield_min, self.yield_max)
        self.is_depleted = True
        self.current_respawn_timer = self.respawn_seconds
        return (self.resource_item_id, qty)

    def update(self, dt: float) -> None:
        super().update(dt)
        if self.is_depleted:
            self.current_respawn_timer -= dt
            if self.current_respawn_timer <= 0:
                self.is_depleted = False
                self.current_respawn_timer = 0.0
