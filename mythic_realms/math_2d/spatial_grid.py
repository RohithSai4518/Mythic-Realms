"""
Mythic Realms - 2D Spatial Hash Grid
====================================
$O(1)$ Spatial Hash Grid for high-performance broadphase collision detection,
proximity queries, AOE target finding, and entity partitioning.
"""

from collections import defaultdict
import math
from typing import Any, Dict, Generic, List, Optional, Set, Tuple, TypeVar

from mythic_realms.math_2d.circle import Circle
from mythic_realms.math_2d.rect import Rect
from mythic_realms.math_2d.vector2 import Vector2

T = TypeVar("T")


class SpatialGrid(Generic[T]):
    """Dynamic spatial hash grid partitioning continuous 2D space into cell buckets."""
    def __init__(self, cell_size: float = 64.0):
        if cell_size <= 0:
            raise ValueError("Cell size must be strictly positive.")
        self.cell_size = cell_size
        self._cells: Dict[Tuple[int, int], Set[T]] = defaultdict(set)
        self._item_cells: Dict[T, Set[Tuple[int, int]]] = defaultdict(set)
        self._item_bounds: Dict[T, Rect] = {}

    def _get_cell_coord(self, x: float, y: float) -> Tuple[int, int]:
        return (math.floor(x / self.cell_size), math.floor(y / self.cell_size))

    def _get_cell_coords_for_rect(self, rect: Rect) -> List[Tuple[int, int]]:
        min_cx, min_cy = self._get_cell_coord(rect.left, rect.top)
        max_cx, max_cy = self._get_cell_coord(rect.right, rect.bottom)
        coords = []
        for cx in range(min_cx, max_cx + 1):
            for cy in range(min_cy, max_cy + 1):
                coords.append((cx, cy))
        return coords

    def insert(self, item: T, bounds: Rect) -> None:
        """Insert or re-index an item with its current bounding box."""
        self.remove(item)
        self._item_bounds[item] = bounds
        cells = self._get_cell_coords_for_rect(bounds)
        for cell in cells:
            self._cells[cell].add(item)
            self._item_cells[item].add(cell)

    def update(self, item: T, bounds: Rect) -> None:
        """Update an item's position and bounding box in the spatial hash."""
        self.insert(item, bounds)

    def remove(self, item: T) -> bool:
        """Remove item from all associated spatial cells."""
        if item not in self._item_cells:
            return False

        for cell in self._item_cells[item]:
            self._cells[cell].discard(item)
            if not self._cells[cell]:
                del self._cells[cell]

        del self._item_cells[item]
        if item in self._item_bounds:
            del self._item_bounds[item]
        return True

    def clear(self) -> None:
        """Remove all tracked items and clear spatial cells."""
        self._cells.clear()
        self._item_cells.clear()
        self._item_bounds.clear()

    def query_rect(self, query_bounds: Rect, exclude: Optional[Set[T]] = None) -> List[T]:
        """Find all items whose bounding box overlaps with query_bounds."""
        cells = self._get_cell_coords_for_rect(query_bounds)
        candidates: Set[T] = set()
        for cell in cells:
            if cell in self._cells:
                candidates.update(self._cells[cell])

        if exclude:
            candidates.difference_update(exclude)

        # Exact narrowphase AABB check
        results = []
        for item in candidates:
            item_box = self._item_bounds.get(item)
            if item_box and item_box.intersects(query_bounds):
                results.append(item)
        return results

    def query_radius(self, center: Vector2, radius: float, exclude: Optional[Set[T]] = None) -> List[T]:
        """Find all items within a circular radius query."""
        circle = Circle(center, radius)
        query_bounds = circle.bounding_box
        candidates = self.query_rect(query_bounds, exclude=exclude)

        # Precise circle vs item bounds check
        results = []
        for item in candidates:
            item_box = self._item_bounds.get(item)
            if item_box and circle.intersects_rect(item_box):
                results.append(item)
        return results

    def query_point(self, point: Vector2) -> List[T]:
        """Find all items containing the specified point."""
        cell = self._get_cell_coord(point.x, point.y)
        results = []
        if cell in self._cells:
            for item in self._cells[cell]:
                item_box = self._item_bounds.get(item)
                if item_box and item_box.contains_point(point):
                    results.append(item)
        return results

    def __len__(self) -> int:
        return len(self._item_bounds)

    @property
    def total_cells(self) -> int:
        return len(self._cells)
