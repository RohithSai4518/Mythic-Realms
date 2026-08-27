"""
Mythic Realms - Major Boss Encounters
=====================================
Hand-crafted major storyline boss encounters featuring bespoke phases,
lore voice lines, and apocalyptic ability rotations.
"""

from typing import Optional

from mythic_realms.ai.ai_controller import AIArchetype
from mythic_realms.combat.combat_manager import CombatManager
from mythic_realms.enemies.boss import Boss, BossPhase, BossPhaseConfig
from mythic_realms.entities.stats import StatType


class BossEncounters:
    """Factory creating the primary narrative climax bosses."""

    @staticmethod
    def create_corrupted_warden(combat_mgr: Optional[CombatManager] = None) -> Boss:
        """Chapter 1 Climax Boss: Ancient guardian of Whispering Woods."""
        b = Boss(name="The Corrupted Warden", max_hp=800.0, xp_reward=650)
        b.stats.base_stats[StatType.PHYSICAL_ATTACK] = 22.0
        b.stats.base_stats[StatType.PHYSICAL_DEFENSE] = 18.0
        b.stats.base_stats[StatType.MOVE_SPEED] = 140.0
        b.width = 48.0
        b.height = 48.0

        b.add_phase_config(
            BossPhaseConfig(
                phase=BossPhase.PHASE_1,
                health_threshold_pct=1.0,
                abilities=["slash", "heavy_strike"],
                voice_line="The roots shall reclaim your bones!"
            )
        )
        b.add_phase_config(
            BossPhaseConfig(
                phase=BossPhase.PHASE_2,
                health_threshold_pct=0.50,
                abilities=["heavy_strike", "whirlwind_cleave"],
                speed_multiplier=1.2,
                damage_multiplier=1.25,
                voice_line="Feel the fury of the corrupted earth!"
            )
        )
        b.add_phase_config(
            BossPhaseConfig(
                phase=BossPhase.ENRAGED,
                health_threshold_pct=0.20,
                abilities=["whirlwind_cleave", "boss_void_slam"],
                speed_multiplier=1.45,
                damage_multiplier=1.5,
                voice_line="WITHER AND PERISH!"
            )
        )

        if combat_mgr:
            b.setup_ai(combat_mgr, AIArchetype.MELEE_AGGRESSIVE)
            b.ai_controller.attack_ability_id = "heavy_strike"
        return b

    @staticmethod
    def create_void_sovereign(combat_mgr: Optional[CombatManager] = None) -> Boss:
        """Final Narrative Boss: Master of the Astral Crown."""
        b = Boss(name="The Void Sovereign", max_hp=2500.0, xp_reward=5000)
        b.stats.base_stats[StatType.MAGIC_ATTACK] = 45.0
        b.stats.base_stats[StatType.PHYSICAL_DEFENSE] = 28.0
        b.stats.base_stats[StatType.MAGIC_DEFENSE] = 35.0
        b.stats.base_stats[StatType.RESIST_ARCANE] = 0.80
        b.stats.base_stats[StatType.MOVE_SPEED] = 175.0
        b.width = 64.0
        b.height = 64.0

        b.add_phase_config(
            BossPhaseConfig(
                phase=BossPhase.PHASE_1,
                health_threshold_pct=1.0,
                abilities=["arcane_missile", "frost_nova"],
                voice_line="Mortal insect... you dare trespass in the Astral Sanctum?"
            )
        )
        b.add_phase_config(
            BossPhaseConfig(
                phase=BossPhase.PHASE_2,
                health_threshold_pct=0.55,
                abilities=["arcane_missile", "flame_burst", "boss_void_slam"],
                speed_multiplier=1.3,
                damage_multiplier=1.35,
                voice_line="Reality bends to my design! Witness true oblivion!"
            )
        )
        b.add_phase_config(
            BossPhaseConfig(
                phase=BossPhase.ENRAGED,
                health_threshold_pct=0.25,
                abilities=["boss_void_slam", "whirlwind_cleave"],
                speed_multiplier=1.6,
                damage_multiplier=1.75,
                voice_line="THE ASTRAL REALMS SHALL BURN WITH YOUR WORLD!"
            )
        )

        if combat_mgr:
            b.setup_ai(combat_mgr, AIArchetype.MELEE_AGGRESSIVE)
            b.ai_controller.attack_ability_id = "boss_void_slam"
        return b
