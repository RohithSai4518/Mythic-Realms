"""
Mythic Realms - Warrior Martial Stances & Battle Arts
=====================================================
Battle stances (Berserker, Iron Turtle, Whirlwind), rage spenders, and poise breaks.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Optional

from mythic_realms.entities.stats import StatModifier, StatType


class StanceType(str, Enum):
    DEFENSIVE_BASTION = "DEFENSIVE_BASTION"
    BERSERKER_FURY = "BERSERKER_FURY"
    DUELIST_PRECISION = "DUELIST_PRECISION"
    BATTLE_HYMN = "BATTLE_HYMN"


@dataclass
class MartialStance:
    id: str
    name: str
    stance_type: StanceType
    stat_modifiers: List[StatModifier]
    stamina_regen_modifier: float = 1.0
    rage_gain_multiplier: float = 1.0
    description: str = ""


class MartialArtsCatalogue:
    STANCES = [
        MartialStance(
            id="stance_bastion",
            name="Iron Bastion Stance",
            stance_type=StanceType.DEFENSIVE_BASTION,
            stat_modifiers=[
                StatModifier("stance_def", StatType.PHYSICAL_DEFENSE, percent_multiplier=0.35),
                StatModifier("stance_hp", StatType.MAX_HEALTH, flat_bonus=80.0),
                StatModifier("stance_spd", StatType.MOVE_SPEED, percent_multiplier=-0.15),
            ],
            stamina_regen_modifier=1.25,
            description="+35% Defense, +80 Max HP, -15% Move Speed. Block efficiency increased."
        ),
        MartialStance(
            id="stance_berserk",
            name="Blood Berserker Stance",
            stance_type=StanceType.BERSERKER_FURY,
            stat_modifiers=[
                StatModifier("stance_atk", StatType.PHYSICAL_ATTACK, percent_multiplier=0.40),
                StatModifier("stance_crit", StatType.CRITICAL_CHANCE, flat_bonus=0.12),
                StatModifier("stance_def", StatType.PHYSICAL_DEFENSE, percent_multiplier=-0.25),
            ],
            rage_gain_multiplier=1.8,
            description="+40% Attack, +12% Crit, -25% Defense. Doubles rage generated on hit."
        ),
        MartialStance(
            id="stance_duelist",
            name="Duelist Flow Stance",
            stance_type=StanceType.DUELIST_PRECISION,
            stat_modifiers=[
                StatModifier("stance_spd", StatType.MOVE_SPEED, percent_multiplier=0.20),
                StatModifier("stance_atk_spd", StatType.ATTACK_SPEED, percent_multiplier=0.25),
            ],
            stamina_regen_modifier=1.15,
            description="+20% Move Speed, +25% Attack Speed. Enhances parry counter timing."
        )
    ]
