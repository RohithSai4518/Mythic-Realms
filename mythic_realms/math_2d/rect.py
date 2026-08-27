"""
Mythic Realms - 2D Axis-Aligned Bounding Box (AABB)
===================================================
Rectangle geometry used for entity bounds, tile collisions, camera viewports,
and UI containment queries.
"""

from dataclasses import dataclass
from typing import Optional, Tuple, Union

from mythic_realms.math_2d.vector2 import Vector2


@dataclass(slots=True)
class Rect:
    x: float
    y: float
    width: float
    height: float

    def __post_init__(self):
        if self.width < 0:
            self.x += self.width
            self.width = abs(self.width)
        if self.height < 0:
            self.y += self.height
            self.height = abs(self.height)

    @property
    def left(self) -> float:
        return self.x

    @property
    def right(self) -> float:
        return self.x + self.width

    @property
    def top(self) -> float:
        return self.y

    @property
    def bottom(self) -> float:
        return self.y + self.height

    @property
    def center_x(self) -> float:
        return self.x + self.width * 0.5

    @property
    def center_y(self) -> float:
        return self.y + self.height * 0.5

    @property
    def center(self) -> Vector2:
        return Vector2(self.center_x, self.center_y)

    @property
    def position(self) -> Vector2:
        return Vector2(self.x, self.y)

    @property
    def size(self) -> Vector2:
        return Vector2(self.width, self.height)

    @property
    def min(self) -> Vector2:
        return Vector2(self.left, self.top)

    @property
    def max(self) -> Vector2:
        return Vector2(self.right, self.bottom)

    def contains_point(self, point: Union[Vector2, Tuple[float, float]]) -> bool:
        """Check if point (x, y) is inside the rectangle bounds."""
        px, py = (point.x, point.y) if isinstance(point, Vector2) else point
        return self.left <= px <= self.right and self.top <= py <= self.bottom

    def contains_rect(self, other: "Rect") -> bool:
        """Check if other rectangle is entirely enclosed within self."""
        return (
            self.left <= other.left
            and self.right >= other.right
            and self.top <= other.top
            and self.bottom >= other.bottom
        )

    def intersects(self, other: "Rect") -> bool:
        """Check if self overlaps with another rectangle (AABB vs AABB)."""
        return not (
            self.right < other.left
            or self.left > other.right
            or self.bottom < other.top
            or self.top > other.bottom
        )

    def intersection(self, other: "Rect") -> Optional["Rect"]:
        """Compute intersecting rectangle, or None if no overlap."""
        if not self.intersects(other):
            return None
        ix = max(self.left, other.left)
        iy = max(self.top, other.top)
        iw = min(self.right, other.right) - ix
        ih = min(self.bottom, other.bottom) - iy
        return Rect(ix, iy, iw, ih)

    def union(self, other: "Rect") -> "Rect":
        """Compute the smallest bounding rectangle containing both self and other."""
        ux = min(self.left, other.left)
        uy = min(self.top, other.top)
        uw = max(self.right, other.right) - ux
        uh = max(self.bottom, other.bottom) - uy
        return Rect(ux, uy, uw, uh)

    def inflate(self, horizontal: float, vertical: float) -> "Rect":
        """Return a new rect expanded outward by given amounts on each side."""
        return Rect(
            self.x - horizontal,
            self.y - vertical,
            self.width + horizontal * 2,
            self.height + vertical * 2
        )

    def translate(self, offset: Union[Vector2, Tuple[float, float]]) -> "Rect":
        """Return a new rect shifted by offset vector."""
        ox, oy = (offset.x, offset.y) if isinstance(offset, Vector2) else offset
        return Rect(self.x + ox, self.y + oy, self.width, self.height)

    def to_tuple(self) -> Tuple[float, float, float, float]:
        return (self.x, self.y, self.width, self.height)

    def to_int_tuple(self) -> Tuple[int, int, int, int]:
        return (int(round(self.x)), int(round(self.y)), int(round(self.width)), int(round(self.height)))

    @classmethod
    def from_center(cls, center: Vector2, width: float, height: float) -> "Rect":
        return cls(center.x - width * 0.5, center.y - height * 0.5, width, height)

    @classmethod
    def from_points(cls, p1: Vector2, p2: Vector2) -> "Rect":
        min_x = min(p1.x, p2.x)
        min_y = min(p1.y, p2.y)
        max_x = max(p1.x, p2.x)
        max_y = max(p1.y, p2.y)
        return cls(min_x, min_y, max_x - min_x, max_y - min_y)
