"""
Mythic Realms - Combat Damage Types & Instances
===============================================
Defines elemental damage types and detailed damage packets.
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Optional


class DamageType(str, Enum):
    PHYSICAL = "PHYSICAL"
    FIRE = "FIRE"
    FROST = "FROST"
    SHOCK = "SHOCK"
    POISON = "POISON"
    ARCANE = "ARCANE"
    TRUE_DAMAGE = "TRUE_DAMAGE"  # Ignores armor and resistances


@dataclass
class DamageInstance:
    base_amount: float
    damage_type: DamageType
    attacker_id: str
    is_critical: bool = False
    critical_multiplier: float = 1.5
    armor_penetration: float = 0.0  # 0.0 to 1.0 (fraction of armor ignored)
    knockback_force: float = 0.0
    status_effect_to_apply: Optional[str] = None
    status_duration: float = 0.0
