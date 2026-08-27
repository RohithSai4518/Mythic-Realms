"""
Mythic Realms - Projectile Simulation Engine
============================================
Simulates linear and homing projectiles (Arrows, Fireballs, Arcane Orbs, Ice Shards)
with collision bounds, lifetime expiration, pierce counts, and particle trails.
"""

from dataclasses import dataclass, field
from typing import List, Optional, Set

from mythic_realms.combat.damage import DamageInstance
from mythic_realms.entities.entity import Entity
from mythic_realms.entities.transform import Transform2D
from mythic_realms.math_2d.vector2 import Vector2


@dataclass(eq=False)
class Projectile(Entity):
    damage: DamageInstance = field(default_factory=lambda: DamageInstance(10.0, None, "unknown")) # type: ignore
    speed: float = 350.0
    direction: Vector2 = field(default_factory=Vector2.right)
    max_range: float = 600.0
    distance_traveled: float = 0.0
    pierce_count: int = 0
    hit_entities: Set[str] = field(default_factory=set)
    homing_target_id: Optional[str] = None
    homing_turn_rate: float = 0.0
    radius: float = 8.0
    particle_color: str = "#FF4500"

    def __post_init__(self):
        self.width = self.radius * 2
        self.height = self.radius * 2
        self.add_tag("projectile")
        self.transform.max_speed = self.speed * 2

    def update(self, dt: float) -> None:
        if not self.is_alive:
            return

        step = self.direction.normalized() * self.speed * dt
        self.transform.position = self.transform.position + step
        self.distance_traveled += step.length()

        if self.distance_traveled >= self.max_range:
            self.destroy()

        super().update(dt)

    def on_hit(self, target_id: str) -> bool:
        """
        Record hit entity. Decrement pierce count.
        Returns True if projectile should continue piercing, False if destroyed.
        """
        self.hit_entities.add(target_id)
        if self.pierce_count > 0:
            self.pierce_count -= 1
            return True
        self.destroy()
        return False
