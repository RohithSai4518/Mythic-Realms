"""
Mythic Realms - World Puzzles & Interactive Mechanisms
======================================================
Pressure plates, sequential floor switches, and locked dungeon doors.
"""

from typing import Any, Callable, List, Optional

from mythic_realms.entities.character import Character
from mythic_realms.entities.entity import Entity
from mythic_realms.math_2d.vector2 import Vector2


class PressurePlate(Entity):
    def __init__(self, plate_id: str, position: Vector2, on_activate: Optional[Callable[[], None]] = None):
        super().__init__(id=plate_id, name="Pressure Plate")
        self.transform.position = position
        self.is_pressed = False
        self.on_activate = on_activate
        self.add_tag("puzzle_element")

    def check_trigger(self, actors: List[Character]) -> bool:
        previously_pressed = self.is_pressed
        self.is_pressed = any(
            actor.is_alive and self.position.distance_to(actor.transform.position) < 28.0
            for actor in actors
        )

        if self.is_pressed and not previously_pressed:
            if self.on_activate:
                self.on_activate()
            return True
        return False


class SequentialSwitchPuzzle:
    """Puzzle requiring stepping on or pulling switches in an exact secret sequence."""

    def __init__(self, puzzle_id: str, correct_sequence: List[str]):
        self.puzzle_id = puzzle_id
        self.correct_sequence = correct_sequence
        self.current_input: List[str] = []
        self.is_solved = False

    def activate_switch(self, switch_id: str) -> bool:
        if self.is_solved:
            return True

        self.current_input.append(switch_id)
        expected_len = len(self.current_input)

        if self.correct_sequence[:expected_len] == self.current_input:
            if expected_len == len(self.correct_sequence):
                self.is_solved = True
                return True # Solved!
            return True # Correct so far
        else:
            # Mistake! Reset sequence
            self.current_input.clear()
            return False


class LockedDungeonDoor(Entity):
    def __init__(self, door_id: str, position: Vector2, required_key_id: str = "iron_key"):
        super().__init__(id=door_id, name="Heavy Iron Portcullis")
        self.transform.position = position
        self.required_key_id = required_key_id
        self.is_locked = True
        self.is_open = False
        self.add_tag("door")

    def unlock_and_open(self, player_inventory: Any) -> bool:
        if not self.is_locked:
            self.is_open = True
            return True

        if hasattr(player_inventory, "has_item") and player_inventory.has_item(self.required_key_id):
            player_inventory.remove_item(self.required_key_id, 1)
            self.is_locked = False
            self.is_open = True
            return True
        return False
