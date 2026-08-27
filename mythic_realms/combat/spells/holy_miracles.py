"""
Mythic Realms - Holy Miracles & Celestial Invocations
=====================================================
Divine restoration, protective sanctums, radiant smites, and resurrection blessings.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Optional

from mythic_realms.combat.damage import DamageInstance, DamageType
from mythic_realms.entities.character import Character
from mythic_realms.entities.stats import CharacterStats, StatType


class HolyRank(int, Enum):
    PRAYER = 1
    MIRACLE = 2
    DIVINE_INTERVENTION = 3


@dataclass
class HolySpell:
    id: str
    name: str
    rank: HolyRank
    mana_cost: float
    cast_time: float
    cooldown: float
    heal_amount: float = 0.0
    damage_amount: float = 0.0
    aoe_radius: float = 0.0
    barrier_shield_hp: float = 0.0
    buff_duration: float = 0.0
    description: str = ""

    def apply_miracle(self, caster: Character, target: Character) -> Dict[str, float]:
        stats = caster.stats
        arc = stats.get_stat(StatType.ARCANA)
        output = {}
        if self.heal_amount > 0:
            total_heal = self.heal_amount + (arc * 1.4)
            target.stats.heal(total_heal)
            output["healed"] = total_heal
        if self.damage_amount > 0:
            total_dmg = self.damage_amount + (arc * 1.6)
            output["damage"] = total_dmg
        return output


class HolyMiraclesCatalogue:
    SPELLS = [
        HolySpell("holy_flash_heal", "Flash of Grace", HolyRank.PRAYER, 18.0, 0.4, 1.5, heal_amount=45.0, description="Rapid burst of restorative golden light healing single ally."),
        HolySpell("holy_radiant_smite", "Radiant Smite", HolyRank.PRAYER, 22.0, 0.6, 3.5, damage_amount=55.0, description="Brings down searing celestial judgment upon an enemy."),
        HolySpell("holy_sacred_barrier", "Aegis of the Seraphim", HolyRank.MIRACLE, 40.0, 0.8, 12.0, barrier_shield_hp=120.0, buff_duration=8.0, description="Conjures a luminous protective shield absorbing incoming damage."),
        HolySpell("holy_circle_of_healing", "Sanctified Circle", HolyRank.MIRACLE, 55.0, 1.2, 14.0, heal_amount=85.0, aoe_radius=140.0, description="Creates a sacred circle on the ground continuously healing all allies within."),
        HolySpell("holy_divine_wrath", "Sunlight Cataclysm", HolyRank.DIVINE_INTERVENTION, 90.0, 2.0, 30.0, damage_amount=210.0, aoe_radius=175.0, description="Channels pure celestial fury incinerating unholy and corrupted enemies."),
    ]

    @classmethod
    def get_spell(cls, spell_id: str) -> Optional[HolySpell]:
        for s in cls.SPELLS:
            if s.id == spell_id:
                return s
        return None
