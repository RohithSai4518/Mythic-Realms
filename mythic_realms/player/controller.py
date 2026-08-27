"""
Mythic Realms - Player Controller & Input Processor
===================================================
Converts raw physical or virtual input actions into character movement,
sprint stamina consumption, evasive roll maneuvers, and ability dispatches.
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Dict, Optional, Set

from mythic_realms.entities.character import Character, CharacterActionState, Direction
from mythic_realms.entities.stats import StatType
from mythic_realms.math_2d.vector2 import Vector2


class InputAction(str, Enum):
    MOVE_UP = "MOVE_UP"
    MOVE_DOWN = "MOVE_DOWN"
    MOVE_LEFT = "MOVE_LEFT"
    MOVE_RIGHT = "MOVE_RIGHT"
    SPRINT = "SPRINT"
    DODGE_ROLL = "DODGE_ROLL"
    PRIMARY_ATTACK = "PRIMARY_ATTACK"
    SPECIAL_ABILITY_1 = "SPECIAL_ABILITY_1"
    SPECIAL_ABILITY_2 = "SPECIAL_ABILITY_2"
    SPECIAL_ABILITY_3 = "SPECIAL_ABILITY_3"
    INTERACT = "INTERACT"
    USE_POTION = "USE_POTION"


class PlayerController:
    """Interprets active inputs and drives player character physics and actions."""
    def __init__(self, character: Character):
        self.character = character
        self.active_actions: Set[InputAction] = set()
        self.is_sprinting = False
        self.roll_cooldown = 0.0
        self.roll_duration = 0.35
        self.roll_speed_multiplier = 2.2

    def press_action(self, action: InputAction) -> None:
        self.active_actions.add(action)

    def release_action(self, action: InputAction) -> None:
        self.active_actions.discard(action)

    def update(self, dt: float) -> None:
        if self.roll_cooldown > 0:
            self.roll_cooldown -= dt

        if not self.character.can_act:
            return

        # Check Dodge Roll trigger
        if InputAction.DODGE_ROLL in self.active_actions and self.roll_cooldown <= 0:
            if self.character.stats.consume_stamina(20.0):
                self._execute_dodge_roll()
                return

        # Compute movement direction vector
        dx = 0.0
        dy = 0.0
        if InputAction.MOVE_UP in self.active_actions:
            dy -= 1.0
        if InputAction.MOVE_DOWN in self.active_actions:
            dy += 1.0
        if InputAction.MOVE_LEFT in self.active_actions:
            dx -= 1.0
        if InputAction.MOVE_RIGHT in self.active_actions:
            dx += 1.0

        move_vec = Vector2(dx, dy).normalized()

        # Sprint handling
        speed = self.character.stats.get_stat(StatType.MOVE_SPEED)
        if InputAction.SPRINT in self.active_actions and move_vec.length_sq() > 0:
            if self.character.stats.consume_stamina(12.0 * dt):
                speed *= 1.45
                self.character.action_state = CharacterActionState.RUNNING
            else:
                self.character.action_state = CharacterActionState.WALKING
        elif move_vec.length_sq() > 0:
            self.character.action_state = CharacterActionState.WALKING
        else:
            self.character.action_state = CharacterActionState.IDLE

        # Apply target velocity to transform
        self.character.transform.velocity = move_vec * speed

    def _execute_dodge_roll(self) -> None:
        """Perform fast invulnerable dash in current facing or movement direction."""
        self.character.action_state = CharacterActionState.ROLLING
        self.character.action_timer = self.roll_duration
        self.character.set_invulnerable(self.roll_duration)
        self.roll_cooldown = 0.8

        speed = self.character.stats.get_stat(StatType.MOVE_SPEED) * self.roll_speed_multiplier

        # Facing to velocity
        facing_map = {
            Direction.UP: Vector2.up(),
            Direction.DOWN: Vector2.down(),
            Direction.LEFT: Vector2.left(),
            Direction.RIGHT: Vector2.right(),
        }
        roll_dir = facing_map.get(self.character.facing, Vector2.down())
        self.character.transform.velocity = roll_dir * speed
