"""
Mythic Realms - 2D Circle Geometry
==================================
Circle bounds for melee strike zones, area-of-effect spells, perception radii,
and sound propagation query zones.
"""

from dataclasses import dataclass
import math
from typing import Tuple, Union

from mythic_realms.math_2d.rect import Rect
from mythic_realms.math_2d.vector2 import Vector2


@dataclass(slots=True)
class Circle:
    center: Vector2
    radius: float

    def contains_point(self, point: Union[Vector2, Tuple[float, float]]) -> bool:
        """Test if point lies within circle radius."""
        pt = point if isinstance(point, Vector2) else Vector2(point[0], point[1])
        return self.center.distance_sq_to(pt) <= (self.radius * self.radius)

    def intersects_circle(self, other: "Circle") -> bool:
        """Test if two circles overlap."""
        r_sum = self.radius + other.radius
        return self.center.distance_sq_to(other.center) <= (r_sum * r_sum)

    def intersects_rect(self, rect: Rect) -> bool:
        """Test circle vs AABB rectangle intersection using closest point clamp."""
        closest_x = max(rect.left, min(self.center.x, rect.right))
        closest_y = max(rect.top, min(self.center.y, rect.bottom))
        closest_point = Vector2(closest_x, closest_y)
        return self.contains_point(closest_point)

    @property
    def bounding_box(self) -> Rect:
        """Return the AABB enclosing this circle."""
        return Rect(
            self.center.x - self.radius,
            self.center.y - self.radius,
            self.radius * 2,
            self.radius * 2
        )
