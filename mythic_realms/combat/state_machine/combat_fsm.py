"""
Mythic Realms - Combat State Machine
====================================
Micro-frame action states: Windup telegraphs, Active strike frames,
Recovery cooldowns, Staggers, and Blocking stances.
"""

from enum import Enum, auto
from typing import Callable, Optional


class CombatActionState(str, Enum):
    IDLE = "IDLE"
    WINDUP = "WINDUP"           # Telegraphed wind-up before hitbox becomes active
    ACTIVE = "ACTIVE"           # Hitbox is actively damaging targets
    RECOVERY = "RECOVERY"       # Post-attack recovery (vulnerable to counters)
    BLOCKING = "BLOCKING"       # Raising shield, reducing incoming damage
    PARRYING = "PARRYING"       # Tight 0.2s parry window
    STAGGERED = "STAGGERED"     # Poise broken, completely helpless


class CombatStateMachine:
    def __init__(self):
        self.state = CombatActionState.IDLE
        self.timer = 0.0
        self.windup_duration = 0.15
        self.active_duration = 0.10
        self.recovery_duration = 0.25
        self.current_attack_id: Optional[str] = None
        self.on_hitbox_activate: Optional[Callable[[str], None]] = None

    @property
    def can_attack(self) -> bool:
        return self.state in (CombatActionState.IDLE, CombatActionState.BLOCKING)

    def trigger_attack(self, attack_id: str, windup: float = 0.15, active: float = 0.10, recovery: float = 0.25) -> bool:
        if not self.can_attack:
            return False

        self.current_attack_id = attack_id
        self.windup_duration = windup
        self.active_duration = active
        self.recovery_duration = recovery
        self.state = CombatActionState.WINDUP
        self.timer = windup
        return True

    def trigger_stagger(self, duration: float = 0.8) -> None:
        self.state = CombatActionState.STAGGERED
        self.timer = duration

    def start_block(self) -> None:
        if self.state == CombatActionState.IDLE:
            self.state = CombatActionState.BLOCKING

    def stop_block(self) -> None:
        if self.state == CombatActionState.BLOCKING:
            self.state = CombatActionState.IDLE

    def update(self, dt: float) -> None:
        if self.state == CombatActionState.IDLE or self.state == CombatActionState.BLOCKING:
            return

        self.timer -= dt
        if self.timer <= 0:
            if self.state == CombatActionState.WINDUP:
                self.state = CombatActionState.ACTIVE
                self.timer = self.active_duration
                if self.on_hitbox_activate and self.current_attack_id:
                    self.on_hitbox_activate(self.current_attack_id)

            elif self.state == CombatActionState.ACTIVE:
                self.state = CombatActionState.RECOVERY
                self.timer = self.recovery_duration

            elif self.state == CombatActionState.RECOVERY or self.state == CombatActionState.STAGGERED:
                self.state = CombatActionState.IDLE
                self.current_attack_id = None
