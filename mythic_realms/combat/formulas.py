"""
Mythic Realms - Combat Mathematical Formulas & Balancing
=========================================================
Formulas for damage mitigation, critical strikes, elemental resistance,
level-difference scaling, and physical knockback vectors.
"""

import math
import random
from typing import Optional, Tuple

from mythic_realms.combat.damage import DamageInstance, DamageType
from mythic_realms.entities.stats import CharacterStats, StatType
from mythic_realms.math_2d.vector2 import Vector2


class CombatFormulas:
    """Mathematical formulas governing all combat damage resolution."""

    @staticmethod
    def calculate_mitigation(damage: float, defense: float, penetration: float = 0.0) -> float:
        """
        Hyperbolic Armor Formula:
        Mitigated = Raw * (100 / (100 + EffectiveDefense))
        Guarantees diminishing returns without hitting complete invulnerability.
        """
        effective_def = max(0.0, defense * (1.0 - max(0.0, min(1.0, penetration))))
        mitigation_ratio = 100.0 / (100.0 + effective_def)
        return max(1.0, damage * mitigation_ratio)

    @staticmethod
    def calculate_elemental_damage(damage: float, resistance: float) -> float:
        """
        Elemental Resistance Formula:
        Resistance between -0.5 (-50% vulnerability) and +0.8 (+80% max resistance).
        """
        clamped_res = max(-0.5, min(0.80, resistance))
        return max(1.0, damage * (1.0 - clamped_res))

    @classmethod
    def resolve_damage(
        cls,
        dmg_instance: DamageInstance,
        target_stats: CharacterStats,
        rng: Optional[random.Random] = None
    ) -> Tuple[float, bool]:
        """
        Compute final damage inflicted on target after defense/resistances and critical strike.
        Returns: (final_damage_amount, was_critical)
        """
        r = rng or random

        # 1. Base Damage Calculation
        raw_damage = dmg_instance.base_amount

        # 2. Critical Strike Check
        is_crit = dmg_instance.is_critical
        if is_crit:
            raw_damage *= dmg_instance.critical_multiplier

        # 3. Mitigation by Damage Type
        final_dmg: float = 0.0

        if dmg_instance.damage_type == DamageType.PHYSICAL:
            defense = target_stats.get_stat(StatType.PHYSICAL_DEFENSE)
            final_dmg = cls.calculate_mitigation(raw_damage, defense, dmg_instance.armor_penetration)

        elif dmg_instance.damage_type == DamageType.FIRE:
            res = target_stats.get_stat(StatType.RESIST_FIRE)
            final_dmg = cls.calculate_elemental_damage(raw_damage, res)

        elif dmg_instance.damage_type == DamageType.FROST:
            res = target_stats.get_stat(StatType.RESIST_FROST)
            final_dmg = cls.calculate_elemental_damage(raw_damage, res)

        elif dmg_instance.damage_type == DamageType.SHOCK:
            res = target_stats.get_stat(StatType.RESIST_SHOCK)
            final_dmg = cls.calculate_elemental_damage(raw_damage, res)

        elif dmg_instance.damage_type == DamageType.POISON:
            res = target_stats.get_stat(StatType.RESIST_POISON)
            final_dmg = cls.calculate_elemental_damage(raw_damage, res)

        elif dmg_instance.damage_type == DamageType.ARCANE:
            res = target_stats.get_stat(StatType.RESIST_ARCANE)
            def_mag = target_stats.get_stat(StatType.MAGIC_DEFENSE)
            mitigated = cls.calculate_mitigation(raw_damage, def_mag, dmg_instance.armor_penetration)
            final_dmg = cls.calculate_elemental_damage(mitigated, res)

        elif dmg_instance.damage_type == DamageType.TRUE_DAMAGE:
            final_dmg = max(1.0, raw_damage)

        # Apply small +/- 5% damage variance for natural gameplay feel
        variance = r.uniform(0.95, 1.05)
        final_dmg = round(max(1.0, final_dmg * variance), 1)

        return (final_dmg, is_crit)

    @staticmethod
    def calculate_knockback_impulse(attacker_pos: Vector2, target_pos: Vector2, force: float) -> Vector2:
        """Compute outward knockback impulse vector from attacker to target."""
        direction = (target_pos - attacker_pos).normalized()
        if direction.length_sq() == 0:
            direction = Vector2.down()
        return direction * force
