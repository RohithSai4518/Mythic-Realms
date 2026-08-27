"""
Mythic Realms - Entity Manager & Lifecycle Orchestrator
=======================================================
Tracks, indexes, and queries all live world entities, synchronizing with
the SpatialGrid for fast spatial queries, group dispatching, and cleanup.
"""

from typing import Dict, List, Optional, Set, Type, TypeVar

from mythic_realms.entities.entity import Entity
from mythic_realms.math_2d.rect import Rect
from mythic_realms.math_2d.spatial_grid import SpatialGrid
from mythic_realms.math_2d.vector2 import Vector2

E = TypeVar("E", bound=Entity)


class EntityManager:
    """Central registry and updater for all live game entities."""
    def __init__(self, spatial_cell_size: float = 64.0):
        self.entities: Dict[str, Entity] = {}
        self.spatial_grid: SpatialGrid[Entity] = SpatialGrid(cell_size=spatial_cell_size)
        self._spawn_queue: List[Entity] = []
        self._pending_removals: Set[str] = set()

    def spawn(self, entity: Entity) -> Entity:
        """Register a newly created entity."""
        self._spawn_queue.append(entity)
        return entity

    def get_entity(self, entity_id: str) -> Optional[Entity]:
        return self.entities.get(entity_id)

    def remove_entity(self, entity_id: str) -> None:
        self._pending_removals.add(entity_id)

    def update(self, dt: float) -> None:
        """Process spawns, update live entities, sync spatial index, and purge dead entities."""
        # 1. Process spawns
        for entity in self._spawn_queue:
            self.entities[entity.id] = entity
            self.spatial_grid.insert(entity, entity.bounding_box)
        self._spawn_queue.clear()

        # 2. Update entities and spatial hash
        for entity_id, entity in list(self.entities.items()):
            if entity_id in self._pending_removals or not entity.is_alive:
                self._pending_removals.add(entity_id)
                continue

            entity.update(dt)
            self.spatial_grid.update(entity, entity.bounding_box)

        # 3. Process removals
        for entity_id in self._pending_removals:
            if entity_id in self.entities:
                entity = self.entities[entity_id]
                self.spatial_grid.remove(entity)
                del self.entities[entity_id]
        self._pending_removals.clear()

    def query_radius(self, center: Vector2, radius: float, tag: Optional[str] = None) -> List[Entity]:
        """Find live entities within radius, optionally matching tag."""
        results = self.spatial_grid.query_radius(center, radius)
        if tag is not None:
            results = [e for e in results if e.has_tag(tag)]
        return results

    def query_rect(self, bounds: Rect, tag: Optional[str] = None) -> List[Entity]:
        """Find live entities overlapping bounding box, optionally matching tag."""
        results = self.spatial_grid.query_rect(bounds)
        if tag is not None:
            results = [e for e in results if e.has_tag(tag)]
        return results

    def get_by_tag(self, tag: str) -> List[Entity]:
        """Retrieve all active entities marked with a specific tag."""
        return [e for e in self.entities.values() if e.has_tag(tag) and e.is_alive]

    def get_by_type(self, entity_cls: Type[E]) -> List[E]:
        """Retrieve all active entities of a given class type."""
        return [e for e in self.entities.values() if isinstance(e, entity_cls) and e.is_alive]

    def clear(self) -> None:
        """Remove all tracked entities."""
        self.entities.clear()
        self.spatial_grid.clear()
        self._spawn_queue.clear()
        self._pending_removals.clear()

    def __len__(self) -> int:
        return len(self.entities)
