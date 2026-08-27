"""
Mythic Realms - 2D Vector Geometry
==================================
Immutable-by-default, high-performance 2D vector mathematics supporting
vector arithmetic, dot/cross products, normalization, rotation, and interpolation.
"""

from dataclasses import dataclass
import math
from typing import Tuple, Union


@dataclass(frozen=True, slots=True)
class Vector2:
    x: float
    y: float

    def __add__(self, other: Union["Vector2", float, int, Tuple[float, float]]) -> "Vector2":
        if isinstance(other, Vector2):
            return Vector2(self.x + other.x, self.y + other.y)
        elif isinstance(other, (int, float)):
            return Vector2(self.x + other, self.y + other)
        elif isinstance(other, (tuple, list)) and len(other) == 2:
            return Vector2(self.x + other[0], self.y + other[1])
        return NotImplemented

    def __radd__(self, other: Union["Vector2", float, int, Tuple[float, float]]) -> "Vector2":
        return self.__add__(other)

    def __sub__(self, other: Union["Vector2", float, int, Tuple[float, float]]) -> "Vector2":
        if isinstance(other, Vector2):
            return Vector2(self.x - other.x, self.y - other.y)
        elif isinstance(other, (int, float)):
            return Vector2(self.x - other, self.y - other)
        elif isinstance(other, (tuple, list)) and len(other) == 2:
            return Vector2(self.x - other[0], self.y - other[1])
        return NotImplemented

    def __rsub__(self, other: Union["Vector2", float, int, Tuple[float, float]]) -> "Vector2":
        if isinstance(other, (int, float)):
            return Vector2(other - self.x, other - self.y)
        elif isinstance(other, (tuple, list)) and len(other) == 2:
            return Vector2(other[0] - self.x, other[1] - self.y)
        return NotImplemented

    def __mul__(self, scalar: Union[float, int, "Vector2"]) -> "Vector2":
        if isinstance(scalar, (int, float)):
            return Vector2(self.x * scalar, self.y * scalar)
        elif isinstance(scalar, Vector2):
            return Vector2(self.x * scalar.x, self.y * scalar.y)
        return NotImplemented

    def __rmul__(self, scalar: Union[float, int, "Vector2"]) -> "Vector2":
        return self.__mul__(scalar)

    def __truediv__(self, scalar: Union[float, int, "Vector2"]) -> "Vector2":
        if isinstance(scalar, (int, float)):
            if scalar == 0:
                raise ZeroDivisionError("Cannot divide Vector2 by zero.")
            return Vector2(self.x / scalar, self.y / scalar)
        elif isinstance(scalar, Vector2):
            if scalar.x == 0 or scalar.y == 0:
                raise ZeroDivisionError("Cannot divide Vector2 by zero component.")
            return Vector2(self.x / scalar.x, self.y / scalar.y)
        return NotImplemented

    def __neg__(self) -> "Vector2":
        return Vector2(-self.x, -self.y)

    def __abs__(self) -> float:
        return self.length()

    def length(self) -> float:
        """Calculate Euclidean magnitude/length of vector."""
        return math.hypot(self.x, self.y)

    def magnitude(self) -> float:
        return self.length()

    def length_sq(self) -> float:
        """Calculate squared magnitude (avoids expensive sqrt for comparisons)."""
        return self.x * self.x + self.y * self.y

    def length_squared(self) -> float:
        return self.length_sq()

    def magnitude_squared(self) -> float:
        return self.length_sq()

    def normalized(self) -> "Vector2":
        """Return unit vector pointing in same direction, or zero vector if length is zero."""
        mag = self.length()
        if mag == 0:
            return Vector2.zero()
        return Vector2(self.x / mag, self.y / mag)

    def dot(self, other: "Vector2") -> float:
        """Compute scalar dot product."""
        return self.x * other.x + self.y * other.y

    def cross(self, other: "Vector2") -> float:
        """Compute 2D cross product scalar (z-component of 3D cross product)."""
        return self.x * other.y - self.y * other.x

    def distance_to(self, other: "Vector2") -> float:
        """Compute Euclidean distance to another point."""
        return (self - other).length()

    def distance_sq_to(self, other: "Vector2") -> float:
        """Compute squared Euclidean distance to another point."""
        return (self - other).length_sq()

    def angle_to(self, other: "Vector2") -> float:
        """Compute signed angle in radians between self and other vector."""
        return math.atan2(self.cross(other), self.dot(other))

    def angle_radians(self) -> float:
        """Return angle in radians from positive X axis."""
        return math.atan2(self.y, self.x)

    def angle_degrees(self) -> float:
        """Return angle in degrees from positive X axis."""
        return math.degrees(self.angle_radians())

    def rotate(self, radians: float) -> "Vector2":
        """Rotate vector counter-clockwise by radians."""
        cos_theta = math.cos(radians)
        sin_theta = math.sin(radians)
        return Vector2(
            self.x * cos_theta - self.y * sin_theta,
            self.x * sin_theta + self.y * cos_theta
        )

    def lerp(self, target: "Vector2", t: float) -> "Vector2":
        """Linear interpolation between self and target by factor t in [0.0, 1.0]."""
        t_clamped = max(0.0, min(1.0, t))
        return Vector2(
            self.x + (target.x - self.x) * t_clamped,
            self.y + (target.y - self.y) * t_clamped
        )

    def clamp_magnitude(self, max_length: float) -> "Vector2":
        """Clamp vector length to a maximum threshold."""
        if max_length <= 0:
            return Vector2.zero()
        mag_sq = self.length_sq()
        if mag_sq > max_length * max_length:
            return self.normalized() * max_length
        return self

    def to_tuple(self) -> Tuple[float, float]:
        return (self.x, self.y)

    def to_int_tuple(self) -> Tuple[int, int]:
        return (int(round(self.x)), int(round(self.y)))

    @classmethod
    def zero(cls) -> "Vector2":
        return cls(0.0, 0.0)

    @classmethod
    def one(cls) -> "Vector2":
        return cls(1.0, 1.0)

    @classmethod
    def up(cls) -> "Vector2":
        return cls(0.0, -1.0)  # Screen-space UP is negative Y

    @classmethod
    def down(cls) -> "Vector2":
        return cls(0.0, 1.0)   # Screen-space DOWN is positive Y

    @classmethod
    def left(cls) -> "Vector2":
        return cls(-1.0, 0.0)

    @classmethod
    def right(cls) -> "Vector2":
        return cls(1.0, 0.0)

    @classmethod
    def from_polar(cls, radius: float, radians: float) -> "Vector2":
        return cls(radius * math.cos(radians), radius * math.sin(radians))
