"""
Mythic Realms - Input Action Mapping & Keybind System
=====================================================
Abstract input mapping, customizable keybinding profiles, and virtual axes.
"""

from enum import Enum, auto
from typing import Callable, Dict, List, Optional, Set

from mythic_realms.math_2d.vector2 import Vector2


class GameAction(str, Enum):
    # Movement
    MOVE_UP = "MOVE_UP"
    MOVE_DOWN = "MOVE_DOWN"
    MOVE_LEFT = "MOVE_LEFT"
    MOVE_RIGHT = "MOVE_RIGHT"
    SPRINT = "SPRINT"
    DODGE_ROLL = "DODGE_ROLL"

    # Combat
    ATTACK_PRIMARY = "ATTACK_PRIMARY"
    ATTACK_HEAVY = "ATTACK_HEAVY"
    BLOCK = "BLOCK"
    PARRY = "PARRY"
    ABILITY_1 = "ABILITY_1"
    ABILITY_2 = "ABILITY_2"
    ABILITY_3 = "ABILITY_3"
    ABILITY_4 = "ABILITY_4"

    # Interaction & UI
    INTERACT = "INTERACT"
    TOGGLE_INVENTORY = "TOGGLE_INVENTORY"
    TOGGLE_QUESTS = "TOGGLE_QUESTS"
    TOGGLE_SKILLS = "TOGGLE_SKILLS"
    TOGGLE_MAP = "TOGGLE_MAP"
    PAUSE = "PAUSE"


class KeybindProfile:
    def __init__(self, name: str = "Default"):
        self.name = name
        self.bindings: Dict[GameAction, List[str]] = {
            GameAction.MOVE_UP: ["w", "up"],
            GameAction.MOVE_DOWN: ["s", "down"],
            GameAction.MOVE_LEFT: ["a", "left"],
            GameAction.MOVE_RIGHT: ["d", "right"],
            GameAction.SPRINT: ["shift", "shift_l", "shift_r"],
            GameAction.DODGE_ROLL: ["space"],
            GameAction.ATTACK_PRIMARY: ["j", "f", "button_left"],
            GameAction.ATTACK_HEAVY: ["k", "button_right"],
            GameAction.BLOCK: ["l"],
            GameAction.ABILITY_1: ["1"],
            GameAction.ABILITY_2: ["2"],
            GameAction.ABILITY_3: ["3"],
            GameAction.ABILITY_4: ["4"],
            GameAction.INTERACT: ["e"],
            GameAction.TOGGLE_INVENTORY: ["i", "tab"],
            GameAction.TOGGLE_QUESTS: ["q"],
            GameAction.TOGGLE_SKILLS: ["k"],
            GameAction.TOGGLE_MAP: ["m"],
            GameAction.PAUSE: ["escape", "p"],
        }

    def bind(self, action: GameAction, key: str) -> None:
        key = key.lower()
        if action not in self.bindings:
            self.bindings[action] = []
        if key not in self.bindings[action]:
            self.bindings[action].append(key)

    def unbind(self, action: GameAction, key: str) -> None:
        key = key.lower()
        if action in self.bindings and key in self.bindings[action]:
            self.bindings[action].remove(key)


class InputManager:
    """Dispatches raw device inputs to high-level game actions."""

    def __init__(self, profile: Optional[KeybindProfile] = None):
        self.profile = profile or KeybindProfile()
        self._pressed_keys: Set[str] = set()
        self._action_listeners: Dict[GameAction, List[Callable[[bool], None]]] = {}

    def on_key_down(self, key_str: str) -> None:
        k = key_str.lower()
        self._pressed_keys.add(k)
        for action, bound_keys in self.profile.bindings.items():
            if k in bound_keys:
                self._dispatch_action(action, True)

    def on_key_up(self, key_str: str) -> None:
        k = key_str.lower()
        self._pressed_keys.discard(k)
        for action, bound_keys in self.profile.bindings.items():
            if k in bound_keys:
                self._dispatch_action(action, False)

    def is_action_held(self, action: GameAction) -> bool:
        bound = self.profile.bindings.get(action, [])
        return any(k in self._pressed_keys for k in bound)

    def get_movement_vector(self) -> Vector2:
        x, y = 0.0, 0.0
        if self.is_action_held(GameAction.MOVE_UP):
            y -= 1.0
        if self.is_action_held(GameAction.MOVE_DOWN):
            y += 1.0
        if self.is_action_held(GameAction.MOVE_LEFT):
            x -= 1.0
        if self.is_action_held(GameAction.MOVE_RIGHT):
            x += 1.0

        vec = Vector2(x, y)
        return vec.normalized() if vec.magnitude_squared() > 0 else vec

    def register_listener(self, action: GameAction, callback: Callable[[bool], None]) -> None:
        if action not in self._action_listeners:
            self._action_listeners[action] = []
        self._action_listeners[action].append(callback)

    def _dispatch_action(self, action: GameAction, is_pressed: bool) -> None:
        for cb in self._action_listeners.get(action, []):
            cb(is_pressed)
