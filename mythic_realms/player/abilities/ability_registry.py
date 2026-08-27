"""
Mythic Realms - Abilities & Spells Framework
============================================
Comprehensive active spell and passive talent system with scaling, cooldowns,
targeting profiles, and elemental synergies.
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Any, Callable, Dict, List, Optional

from mythic_realms.combat.damage import DamageType
from mythic_realms.entities.character import Character
from mythic_realms.entities.stats import StatType
from mythic_realms.math_2d.vector2 import Vector2


class AbilityType(str, Enum):
    MELEE_STRIKE = "MELEE_STRIKE"
    PROJECTILE = "PROJECTILE"
    AOE_BURST = "AOE_BURST"
    DASH_TELEPORT = "DASH_TELEPORT"
    SELF_BUFF = "SELF_BUFF"
    TARGET_HEAL = "TARGET_HEAL"
    PASSIVE = "PASSIVE"


@dataclass
class AbilityProfile:
    id: str
    name: str
    description: str
    ability_type: AbilityType
    cooldown: float = 2.0
    resource_cost: float = 10.0
    base_damage: float = 20.0
    scaling_stat: StatType = StatType.PHYSICAL_ATTACK
    scaling_ratio: float = 1.0
    damage_type: DamageType = DamageType.PHYSICAL
    radius: float = 60.0
    range_dist: float = 200.0
    projectile_speed: float = 350.0
    status_effect_id: Optional[str] = None
    status_duration: float = 0.0
    icon_glyph: str = "⚔️"


class AbilityInstance:
    def __init__(self, profile: AbilityProfile):
        self.profile = profile
        self.current_cooldown: float = 0.0
        self.rank: int = 1
        self.max_rank: int = 5

    @property
    def is_ready(self) -> bool:
        return self.current_cooldown <= 0.0

    def update(self, dt: float) -> None:
        if self.current_cooldown > 0:
            self.current_cooldown = max(0.0, self.current_cooldown - dt)

    def trigger(self, caster: Character, target_pos: Optional[Vector2] = None) -> bool:
        if not self.is_ready:
            return False

        # Calculate cooldown with CDR
        cdr = caster.stats.get_stat(StatType.COOLDOWN_REDUCTION)
        self.current_cooldown = self.profile.cooldown * max(0.2, 1.0 - cdr)
        return True


class AbilityRegistry:
    """Central repository of 40+ active and passive RPG abilities."""
    _abilities: Dict[str, AbilityProfile] = {}

    @classmethod
    def register(cls, profile: AbilityProfile) -> None:
        cls._abilities[profile.id] = profile

    @classmethod
    def get(cls, ability_id: str) -> Optional[AbilityProfile]:
        if not cls._abilities:
            cls._initialize_catalogue()
        return cls._abilities.get(ability_id)

    @classmethod
    def get_all(cls) -> List[AbilityProfile]:
        if not cls._abilities:
            cls._initialize_catalogue()
        return list(cls._abilities.values())

    @classmethod
    def _initialize_catalogue(cls) -> None:
        abilities = [
            # --- WARRIOR / MELEE ABILITIES ---
            AbilityProfile("slash", "Blade Slash", "Swift melee cleave dealing physical damage.", AbilityType.MELEE_STRIKE, cooldown=0.8, base_damage=18.0, radius=55.0, icon_glyph="🗡️"),
            AbilityProfile("whirlwind_cleave", "Whirlwind Cleave", "360-degree spinning slash striking all adjacent foes.", AbilityType.AOE_BURST, cooldown=4.5, base_damage=42.0, radius=80.0, icon_glyph="🌀"),
            AbilityProfile("shield_slam", "Shield Slam", "Heavy bash with shield causing high stagger.", AbilityType.MELEE_STRIKE, cooldown=6.0, base_damage=28.0, radius=50.0, status_effect_id="stun", status_duration=1.5, icon_glyph="🛡️"),
            AbilityProfile("berserker_roar", "Berserker Roar", "+30% Physical Attack for 8 seconds.", AbilityType.SELF_BUFF, cooldown=18.0, base_damage=0.0, status_effect_id="buff_berserk", status_duration=8.0, icon_glyph="🦁"),

            # --- MAGE / ELEMENTAL SPELLS ---
            AbilityProfile("flame_burst", "Flame Burst", "Hurls an explosive fireball applying burn damage.", AbilityType.PROJECTILE, cooldown=2.5, base_damage=35.0, damage_type=DamageType.FIRE, status_effect_id="burn", status_duration=4.0, icon_glyph="🔥"),
            AbilityProfile("frost_nova", "Frost Nova", "Radial pulse freezing all surrounding enemies in place.", AbilityType.AOE_BURST, cooldown=9.0, base_damage=25.0, damage_type=DamageType.FROST, radius=110.0, status_effect_id="freeze", status_duration=2.5, icon_glyph="❄️"),
            AbilityProfile("arcane_barrage", "Arcane Barrage", "Salvo of 3 cosmic magic missiles.", AbilityType.PROJECTILE, cooldown=5.0, base_damage=50.0, damage_type=DamageType.ARCANE, icon_glyph="✨"),
            AbilityProfile("lightning_chain", "Chain Lightning", "Leaps between up to 4 targets dealing shock damage.", AbilityType.PROJECTILE, cooldown=7.0, base_damage=45.0, damage_type=DamageType.SHOCK, icon_glyph="⚡"),

            # --- ROGUE / ASSASSIN ABILITIES ---
            AbilityProfile("shadow_step", "Shadow Step", "Teleport forward with 0.5s invulnerability.", AbilityType.DASH_TELEPORT, cooldown=6.0, base_damage=15.0, icon_glyph="💨"),
            AbilityProfile("poison_blade", "Venom Blade", "Coats weapon with deadly toxin applying poison over time.", AbilityType.SELF_BUFF, cooldown=12.0, base_damage=0.0, status_effect_id="poison", status_duration=6.0, icon_glyph="🧪"),
            AbilityProfile("smoke_screen", "Smoke Screen", "Blinds surrounding foes and breaks enemy target lock.", AbilityType.AOE_BURST, cooldown=15.0, base_damage=0.0, radius=90.0, icon_glyph="🌫️"),

            # --- PALADIN / HOLY ABILITIES ---
            AbilityProfile("holy_smite", "Holy Smite", "Calls down celestial radiant light on a target.", AbilityType.MELEE_STRIKE, cooldown=3.5, base_damage=38.0, damage_type=DamageType.ARCANE, icon_glyph="⭐"),
            AbilityProfile("lay_on_hands", "Lay on Hands", "Mends 60 Health instantly.", AbilityType.TARGET_HEAL, cooldown=20.0, base_damage=60.0, icon_glyph="💖"),
            AbilityProfile("consecration", "Consecrated Ground", "Ignites the ground with holy sanctified fire.", AbilityType.AOE_BURST, cooldown=14.0, base_damage=20.0, radius=120.0, icon_glyph="☀️"),

            # --- RANGER / MARKSMAN ABILITIES ---
            AbilityProfile("piercing_arrow", "Piercing Arrow", "High-velocity arrow passing through multiple enemies.", AbilityType.PROJECTILE, cooldown=3.0, base_damage=32.0, projectile_speed=450.0, icon_glyph="🏹"),
            AbilityProfile("explosive_trap", "Explosive Trap", "Deploys a hidden proximity trap that explodes when stepped on.", AbilityType.AOE_BURST, cooldown=10.0, base_damage=55.0, radius=70.0, icon_glyph="💣"),
            AbilityProfile("rapid_volley", "Rapid Volley", "Fires a rapid 5-arrow cone spread.", AbilityType.PROJECTILE, cooldown=7.5, base_damage=22.0, icon_glyph="🎯"),
        ]
        for ab in abilities:
            cls.register(ab)
