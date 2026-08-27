"""
Mythic Realms - 2D Transform & Kinematics
=========================================
Tracks position, velocity, acceleration, orientation, and physics integration.
"""

from dataclasses import dataclass, field
import math
from typing import Optional

from mythic_realms.math_2d.vector2 import Vector2


@dataclass
class Transform2D:
    position: Vector2 = field(default_factory=Vector2.zero)
    velocity: Vector2 = field(default_factory=Vector2.zero)
    acceleration: Vector2 = field(default_factory=Vector2.zero)
    rotation: float = 0.0  # Radians
    scale: Vector2 = field(default_factory=Vector2.one)
    friction: float = 0.88  # Damping applied per second when no input
    max_speed: float = 300.0

    def integrate(self, dt: float) -> None:
        """Semi-implicit Euler integration with friction and speed limiting."""
        # Update velocity with acceleration
        self.velocity = self.velocity + (self.acceleration * dt)

        # Apply friction
        if self.friction > 0:
            damping = math.pow(self.friction, dt * 60.0)
            self.velocity = self.velocity * damping

        # Clamp max speed
        if self.max_speed > 0:
            self.velocity = self.velocity.clamp_magnitude(self.max_speed)

        # Update position with velocity
        self.position = self.position + (self.velocity * dt)

        # Reset acceleration after consumption
        self.acceleration = Vector2.zero()

    def add_force(self, force: Vector2, mass: float = 1.0) -> None:
        """Apply an instantaneous force vector to acceleration."""
        if mass <= 0:
            mass = 1.0
        self.acceleration = self.acceleration + (force / mass)

    def add_impulse(self, impulse: Vector2, mass: float = 1.0) -> None:
        """Apply an instantaneous change directly to velocity."""
        if mass <= 0:
            mass = 1.0
        self.velocity = self.velocity + (impulse / mass)

    def look_at(self, target_position: Vector2) -> None:
        """Set rotation to face target position."""
        direction = target_position - self.position
        if direction.length_sq() > 0:
            self.rotation = direction.angle_radians()

    @property
    def forward(self) -> Vector2:
        """Unit vector in the current facing direction."""
        return Vector2(math.cos(self.rotation), math.sin(self.rotation))
