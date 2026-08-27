"""
Mythic Realms - Base Entity
===========================
Base game entity with unique ID, tag filtering, 2D transform,
bounding box calculation, custom component attachment, and lifetime management.
"""

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional, Set
import uuid

from mythic_realms.entities.transform import Transform2D
from mythic_realms.math_2d.rect import Rect
from mythic_realms.math_2d.vector2 import Vector2


@dataclass(eq=False)
class Entity:
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = "Entity"
    tags: Set[str] = field(default_factory=set)
    transform: Transform2D = field(default_factory=Transform2D)
    width: float = 32.0
    height: float = 32.0
    is_active: bool = True
    is_alive: bool = True
    layer: int = 0
    lifetime: Optional[float] = None
    components: Dict[str, Any] = field(default_factory=dict)

    def __hash__(self) -> int:
        return hash(self.id)

    def __eq__(self, other: Any) -> bool:
        if isinstance(other, Entity):
            return self.id == other.id
        return False

    def update(self, dt: float) -> None:
        """Update physics transform, component updates, and lifetime countdown."""
        if not self.is_active:
            return

        if self.lifetime is not None:
            self.lifetime -= dt
            if self.lifetime <= 0:
                self.is_alive = False

        self.transform.integrate(dt)

        for comp in self.components.values():
            if hasattr(comp, "update") and callable(comp.update):
                comp.update(dt)

    @property
    def bounding_box(self) -> Rect:
        """Calculate current axis-aligned bounding box centered at entity position."""
        return Rect.from_center(self.transform.position, self.width, self.height)

    @property
    def position(self) -> Vector2:
        return self.transform.position

    @position.setter
    def position(self, val: Vector2) -> None:
        self.transform.position = val

    def add_tag(self, tag: str) -> None:
        self.tags.add(tag)

    def has_tag(self, tag: str) -> bool:
        return tag in self.tags

    def add_component(self, name: str, component: Any) -> None:
        self.components[name] = component

    def get_component(self, name: str) -> Optional[Any]:
        return self.components.get(name)

    def destroy(self) -> None:
        self.is_alive = False
        self.is_active = False
