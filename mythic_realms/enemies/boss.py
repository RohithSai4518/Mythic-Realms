"""
Mythic Realms - Multi-Phase Boss Encounter Controller
=====================================================
Stateful boss entity executing phase transitions at health thresholds,
enraged attack speeds, arena hazards, and phase-specific attack rotations.
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Callable, List, Optional

from mythic_realms.combat.combat_manager import CombatManager
from mythic_realms.enemies.enemy import Enemy, EnemyTier
from mythic_realms.entities.stats import StatModifier, StatType
from mythic_realms.math_2d.vector2 import Vector2


class BossPhase(int, Enum):
    PHASE_1 = 1
    PHASE_2 = 2
    ENRAGED = 3


@dataclass
class BossPhaseConfig:
    phase: BossPhase
    health_threshold_pct: float  # e.g. 0.60 for 60% HP
    abilities: List[str]
    speed_multiplier: float = 1.0
    damage_multiplier: float = 1.0
    voice_line: str = ""


class Boss(Enemy):
    """Multi-phase major boss entity with health bar scaling and phase transitions."""
    def __init__(self, name: str, max_hp: float = 1200.0, xp_reward: int = 1000):
        super().__init__(name=name, tier=EnemyTier.MAJOR_BOSS, xp_reward=xp_reward)
        self.stats.base_stats[StatType.MAX_HEALTH] = max_hp
        self.stats.current_health = max_hp
        self.current_phase: BossPhase = BossPhase.PHASE_1
        self.phases: List[BossPhaseConfig] = []
        self.on_phase_change_callbacks: List[Callable[[BossPhase], None]] = []
        self.arena_center: Vector2 = Vector2.zero()
        self.arena_radius: float = 400.0

    def add_phase_config(self, config: BossPhaseConfig) -> None:
        self.phases.append(config)
        self.phases.sort(key=lambda p: p.health_threshold_pct, reverse=True)

    def update(self, dt: float) -> None:
        super().update(dt)
        self._check_phase_transition()

    def _check_phase_transition(self) -> None:
        """Evaluate current HP ratio against phase trigger thresholds."""
        max_hp = self.stats.get_stat(StatType.MAX_HEALTH)
        if max_hp <= 0:
            return
        hp_pct = self.stats.current_health / max_hp

        for p_cfg in self.phases:
            if hp_pct <= p_cfg.health_threshold_pct and p_cfg.phase.value > self.current_phase.value:
                self._transition_to_phase(p_cfg)
                break

    def _transition_to_phase(self, p_cfg: BossPhaseConfig) -> None:
        self.current_phase = p_cfg.phase
        # Grant temporary invulnerability burst during phase shift
        self.set_invulnerable(1.5)

        # Apply stat enhancements
        if p_cfg.damage_multiplier > 1.0:
            self.stats.add_modifier(
                StatModifier(
                    source="boss_enrage_dmg",
                    stat_type=StatType.PHYSICAL_ATTACK,
                    percent_multiplier=p_cfg.damage_multiplier - 1.0
                )
            )
        if p_cfg.speed_multiplier > 1.0:
            self.stats.add_modifier(
                StatModifier(
                    source="boss_enrage_spd",
                    stat_type=StatType.MOVE_SPEED,
                    percent_multiplier=p_cfg.speed_multiplier - 1.0
                )
            )

        for cb in self.on_phase_change_callbacks:
            cb(self.current_phase)
