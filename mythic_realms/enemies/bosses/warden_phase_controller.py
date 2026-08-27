"""
Mythic Realms - Multi-Phase Major Boss Controllers
===================================================
3-Phase state machines for The Corrupted Warden, The Abyssal Leviathan,
and The Void Sovereign with phase shift transitions and arena hazards.
"""

from enum import Enum, auto
from typing import Any, Callable, List, Optional

from mythic_realms.combat.damage import DamageInstance, DamageType
from mythic_realms.entities.character import Character
from mythic_realms.math_2d.vector2 import Vector2


class BossPhase(int, Enum):
    PHASE_1 = 1
    PHASE_2 = 2
    PHASE_3_ENRAGED = 3


class CorruptedWardenPhaseController:
    """Boss State Controller for The Corrupted Warden (Act I Climax)."""

    def __init__(self, boss_entity: Character):
        self.boss = boss_entity
        self.phase = BossPhase.PHASE_1
        self.phase_transition_invulnerable = False
        self.special_attack_timer = 5.0

    def update(self, dt: float, player: Character, combat_manager: Any) -> Optional[str]:
        max_hp = self.boss.stats.get_stat(self.boss.stats.base_stats.get(None, 1000)) # type: ignore
        hp_ratio = self.boss.stats.current_health / max(1.0, max_hp)

        # Check Phase Shifts
        if self.phase == BossPhase.PHASE_1 and hp_ratio <= 0.65:
            self.phase = BossPhase.PHASE_2
            self.special_attack_timer = 2.0
            return "PHASE_2_STARTED"

        elif self.phase == BossPhase.PHASE_2 and hp_ratio <= 0.30:
            self.phase = BossPhase.PHASE_3_ENRAGED
            self.special_attack_timer = 1.0
            return "PHASE_3_ENRAGED"

        # Execute Phase Specific Routine
        self.special_attack_timer -= dt
        if self.special_attack_timer <= 0:
            if self.phase == BossPhase.PHASE_1:
                self.special_attack_timer = 5.5
                # Heavy Ground Smash
                combat_manager.trigger_attack(self.boss, "slash", target_pos=player.transform.position)
                return "GROUND_SMASH"

            elif self.phase == BossPhase.PHASE_2:
                self.special_attack_timer = 4.0
                # Poison Brambles AoE
                return "POISON_BRAMBLES"

            elif self.phase == BossPhase.PHASE_3_ENRAGED:
                self.special_attack_timer = 2.5
                # Frenzied Cleave + Speed Burst
                combat_manager.trigger_attack(self.boss, "whirlwind_cleave")
                return "FRENZIED_WHIRLWIND"

        return None


class VoidSovereignPhaseController:
    """Boss State Controller for The Void Sovereign (Final Campaign Climax)."""

    def __init__(self, boss_entity: Character):
        self.boss = boss_entity
        self.phase = BossPhase.PHASE_1
        self.meteor_timer = 6.0

    def update(self, dt: float, player: Character, combat_manager: Any) -> Optional[str]:
        max_hp = self.boss.stats.get_stat(self.boss.stats.base_stats.get(None, 3500)) # type: ignore
        hp_ratio = self.boss.stats.current_health / max(1.0, max_hp)

        if self.phase == BossPhase.PHASE_1 and hp_ratio <= 0.60:
            self.phase = BossPhase.PHASE_2
            return "VOID_STORM_PHASE"
        elif self.phase == BossPhase.PHASE_2 and hp_ratio <= 0.25:
            self.phase = BossPhase.PHASE_3_ENRAGED
            return "ASTRAL_COLLAPSE_PHASE"

        self.meteor_timer -= dt
        if self.meteor_timer <= 0:
            self.meteor_timer = 3.5 if self.phase == BossPhase.PHASE_3_ENRAGED else 5.5
            return "CALL_ASTRAL_METEOR"

        return None
