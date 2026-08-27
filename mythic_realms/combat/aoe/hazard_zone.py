"""
Mythic Realms - Lingering AoE Hazards & Projectile Homing
=========================================================
Persistent elemental hazard zones: Fire pools, poison miasma, and ice rings.
"""

from dataclasses import dataclass, field
from typing import List, Optional

from mythic_realms.combat.damage import DamageInstance, DamageType
from mythic_realms.entities.character import Character
from mythic_realms.entities.entity import Entity
from mythic_realms.math_2d.vector2 import Vector2


@dataclass(eq=False)
class HazardZone(Entity):
    damage_per_tick: float = 12.0
    damage_type: DamageType = DamageType.FIRE
    radius: float = 75.0
    tick_interval: float = 0.5
    status_effect_id: Optional[str] = "burn"
    caster_id: str = "unknown"
    particle_color: str = "#FF4500"

    def __post_init__(self):
        self._tick_timer = self.tick_interval

    def update(self, dt: float) -> None:
        super().update(dt)
        self._tick_timer -= dt

    def is_tick_ready(self) -> bool:
        if self._tick_timer <= 0:
            self._tick_timer = self.tick_interval
            return True
        return False


class HomingProjectileLogic:
    @staticmethod
    def calculate_homing_velocity(
        current_pos: Vector2,
        current_vel: Vector2,
        target_pos: Vector2,
        speed: float,
        turn_rate: float,
        dt: float
    ) -> Vector2:
        """Gradually steer projectile velocity towards moving target position."""
        desired_dir = (target_pos - current_pos).normalized()
        current_dir = current_vel.normalized()

        # Slerp direction towards desired
        t = min(1.0, turn_rate * dt)
        steered_dir = current_dir.lerp(desired_dir, t).normalized()
        return steered_dir * speed
