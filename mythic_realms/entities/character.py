"""
Mythic Realms - Base Character Entity
=====================================
Living character representation possessing combat stats, 4-directional facing,
animation state tracking, and invulnerability frame cooldowns.
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Optional

from mythic_realms.entities.entity import Entity
from mythic_realms.entities.stats import CharacterStats, StatType
from mythic_realms.math_2d.vector2 import Vector2


class Direction(str, Enum):
    UP = "UP"
    DOWN = "DOWN"
    LEFT = "LEFT"
    RIGHT = "RIGHT"


class CharacterActionState(str, Enum):
    IDLE = "IDLE"
    WALKING = "WALKING"
    RUNNING = "RUNNING"
    ATTACKING = "ATTACKING"
    CASTING = "CASTING"
    ROLLING = "ROLLING"
    STUNNED = "STUNNED"
    DEAD = "DEAD"


@dataclass(eq=False)
class Character(Entity):
    stats: CharacterStats = field(default_factory=CharacterStats)
    facing: Direction = Direction.DOWN
    action_state: CharacterActionState = CharacterActionState.IDLE
    invulnerability_timer: float = 0.0
    action_timer: float = 0.0
    is_player: bool = False

    def update(self, dt: float) -> None:
        super().update(dt)
        self.stats.update(dt)

        if self.invulnerability_timer > 0:
            self.invulnerability_timer -= dt

        if self.action_timer > 0:
            self.action_timer -= dt
            if self.action_timer <= 0:
                if self.action_state in (CharacterActionState.ATTACKING, CharacterActionState.CASTING, CharacterActionState.ROLLING, CharacterActionState.STUNNED):
                    self.action_state = CharacterActionState.IDLE

        # Check death
        if not self.stats.is_alive and self.action_state != CharacterActionState.DEAD:
            self.action_state = CharacterActionState.DEAD
            self.is_alive = False

        # Update facing direction based on non-zero velocity if not currently locked in attack
        if self.action_state not in (CharacterActionState.ATTACKING, CharacterActionState.CASTING):
            vel = self.transform.velocity
            if vel.length_sq() > 1.0:
                if abs(vel.x) > abs(vel.y):
                    self.facing = Direction.RIGHT if vel.x > 0 else Direction.LEFT
                else:
                    self.facing = Direction.DOWN if vel.y > 0 else Direction.UP
                self.action_state = CharacterActionState.WALKING
            elif self.action_state == CharacterActionState.WALKING:
                self.action_state = CharacterActionState.IDLE

    def set_invulnerable(self, duration: float) -> None:
        self.invulnerability_timer = max(self.invulnerability_timer, duration)

    @property
    def is_invulnerable(self) -> bool:
        return self.invulnerability_timer > 0.0

    @property
    def can_act(self) -> bool:
        return self.is_alive and self.action_state not in (
            CharacterActionState.STUNNED,
            CharacterActionState.DEAD,
            CharacterActionState.ROLLING
        )
