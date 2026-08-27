"""
Mythic Realms - Shadow & Assassin Techniques
============================================
Stealth arts, backstab critical multipliers, poison coating, smoke bombs, and shadow clones.
"""

from dataclasses import dataclass
from enum import Enum
from typing import Dict, List, Optional

from mythic_realms.combat.damage import DamageInstance, DamageType
from mythic_realms.entities.stats import CharacterStats, StatType


@dataclass
class ShadowTechnique:
    id: str
    name: str
    energy_cost: float
    cooldown: float
    base_damage: float
    critical_bonus: float
    stealth_required: bool = False
    bleed_damage: float = 0.0
    poison_duration: float = 0.0
    description: str = ""

    def calculate_strike(self, stats: CharacterStats, is_from_stealth: bool) -> DamageInstance:
        agi = stats.get_stat(StatType.AGILITY)
        atk = stats.get_stat(StatType.PHYSICAL_ATTACK)
        multiplier = 2.5 if (self.stealth_required and is_from_stealth) else 1.0
        dmg = (self.base_damage + (atk * 1.2) + (agi * 1.5)) * multiplier
        return DamageInstance(
            base_amount=dmg,
            damage_type=DamageType.PHYSICAL,
            is_critical=is_from_stealth or (stats.get_stat(StatType.CRITICAL_CHANCE) + self.critical_bonus > 0.4),
            critical_multiplier=2.2,
            attacker_id="assassin"
        )


class ShadowTechniquesCatalogue:
    TECHNIQUES = [
        ShadowTechnique("shadow_backstab", "Shadowstrike Backstab", 25.0, 2.0, 48.0, 0.25, stealth_required=True, description="Lethal strike from behind dealing 250% critical damage."),
        ShadowTechnique("shadow_poison_slash", "Venomous Flurry", 35.0, 4.0, 62.0, 0.10, poison_duration=6.0, description="Rapid three-hit slash coating wounds in toxic venom."),
        ShadowTechnique("shadow_smoke_veil", "Vanish into Mists", 20.0, 16.0, 0.0, 0.0, description="Drops blinding smoke bomb, breaking combat aggro and entering stealth."),
        ShadowTechnique("shadow_blade_dance", "Death Lotus Dance", 60.0, 22.0, 140.0, 0.20, bleed_damage=35.0, description="Whirlwind of poisoned blades striking all targets within 100px."),
    ]
