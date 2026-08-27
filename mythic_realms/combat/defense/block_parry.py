"""
Mythic Realms - Block, Parry, and Poise Defense Engine
======================================================
Defensive stances: Frontal shield blocking, timed parries with counter-stagger,
and posture poise break meter.
"""

from enum import Enum, auto
import math
from typing import Tuple

from mythic_realms.combat.damage import DamageInstance
from mythic_realms.entities.character import Character, Direction
from mythic_realms.math_2d.vector2 import Vector2


class DefenseResult(str, Enum):
    DIRECT_HIT = "DIRECT_HIT"
    BLOCKED = "BLOCKED"
    PARRIED = "PARRIED"
    DODGED = "DODGED"


class BlockParrySystem:
    @staticmethod
    def is_facing_source(defender: Character, attack_source_pos: Vector2) -> bool:
        """Check if incoming attack is within defender's frontal 140-degree shield arc."""
        to_attacker = (attack_source_pos - defender.transform.position)
        if to_attacker.magnitude_squared() == 0:
            return True

        facing_vec = Vector2(0, 1) # Default DOWN
        if defender.facing == Direction.UP:
            facing_vec = Vector2(0, -1)
        elif defender.facing == Direction.LEFT:
            facing_vec = Vector2(-1, 0)
        elif defender.facing == Direction.RIGHT:
            facing_vec = Vector2(1, 0)

        dot = facing_vec.dot(to_attacker.normalized())
        return dot > -0.25 # ~140 degree arc

    @classmethod
    def evaluate_incoming_hit(
        cls,
        defender: Character,
        damage_packet: DamageInstance,
        is_blocking: bool,
        parry_window_active: bool
    ) -> Tuple[DefenseResult, float]:
        """Returns (DefenseResult, final_mitigated_damage)."""
        if defender.invulnerability_timer > 0:
            return (DefenseResult.DODGED, 0.0)

        is_front = cls.is_facing_source(defender, damage_packet.source_position) if damage_packet.source_position else True

        if parry_window_active and is_front:
            # Perfect Parry: 0 damage + counters attacker
            return (DefenseResult.PARRIED, 0.0)

        if is_blocking and is_front:
            # Shield Block: Mitigate 75% physical damage, costs stamina
            stamina_cost = damage_packet.raw_amount * 0.4
            if defender.stats.current_stamina >= stamina_cost:
                defender.stats.current_stamina -= stamina_cost
                mitigated = damage_packet.raw_amount * 0.25
                return (DefenseResult.BLOCKED, mitigated)

        return (DefenseResult.DIRECT_HIT, damage_packet.raw_amount)


class PoiseSystem:
    """Manages posture bar, hyper-armor resistance, and stagger thresholds."""

    def __init__(self, max_poise: float = 100.0, regen_rate: float = 20.0):
        self.max_poise = max_poise
        self.current_poise = max_poise
        self.regen_rate = regen_rate
        self.regen_delay_timer = 0.0

    def apply_poise_damage(self, amount: float) -> bool:
        """Apply poise damage. Returns True if poise was broken (Staggered)."""
        self.current_poise -= amount
        self.regen_delay_timer = 2.5

        if self.current_poise <= 0:
            self.current_poise = self.max_poise # Reset after break
            return True # Broken!
        return False

    def update(self, dt: float) -> None:
        if self.regen_delay_timer > 0:
            self.regen_delay_timer -= dt
        elif self.current_poise < self.max_poise:
            self.current_poise = min(self.max_poise, self.current_poise + self.regen_rate * dt)
