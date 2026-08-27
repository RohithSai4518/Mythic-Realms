"""
Mythic Realms - Attack Profiles & Ability Definitions
=====================================================
Declarative data models and execution helpers for player and enemy attacks,
spells, melee arcs, and radial bursts.
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Callable, List, Optional

from mythic_realms.combat.damage import DamageInstance, DamageType
from mythic_realms.math_2d.vector2 import Vector2


class AttackShape(str, Enum):
    MELEE_ARC = "MELEE_ARC"      # Sector arc in front of attacker
    PROJECTILE = "PROJECTILE"    # Spawned moving projectile entity
    RADIAL_BURST = "RADIAL_BURST" # Full 360 circle around caster
    LINE_BEAM = "LINE_BEAM"      # Straight penetrating beam


@dataclass
class AttackProfile:
    id: str
    name: str
    damage_type: DamageType
    shape: AttackShape
    base_damage: float
    stamina_cost: float = 0.0
    mana_cost: float = 0.0
    cooldown: float = 1.0
    range_radius: float = 48.0
    arc_degrees: float = 90.0
    cast_time: float = 0.0
    recovery_time: float = 0.2
    knockback_force: float = 50.0
    projectile_speed: float = 300.0
    pierce_count: int = 0
    status_effect: Optional[str] = None
    status_duration: float = 0.0
    description: str = ""


class AttackRegistry:
    """Catalogue of standard player and monster attack profiles."""
    _profiles = {
        # Melee Basics
        "slash": AttackProfile(
            id="slash",
            name="Sword Slash",
            damage_type=DamageType.PHYSICAL,
            shape=AttackShape.MELEE_ARC,
            base_damage=18.0,
            stamina_cost=8.0,
            cooldown=0.35,
            range_radius=44.0,
            arc_degrees=110.0,
            knockback_force=80.0,
            description="Quick frontal sword slash."
        ),
        "heavy_strike": AttackProfile(
            id="heavy_strike",
            name="Heavy Strike",
            damage_type=DamageType.PHYSICAL,
            shape=AttackShape.MELEE_ARC,
            base_damage=36.0,
            stamina_cost=20.0,
            cooldown=3.0,
            range_radius=52.0,
            arc_degrees=90.0,
            knockback_force=200.0,
            description="Powerful overhead smash delivering heavy knockback."
        ),
        "whirlwind_cleave": AttackProfile(
            id="whirlwind_cleave",
            name="Whirlwind Cleave",
            damage_type=DamageType.PHYSICAL,
            shape=AttackShape.RADIAL_BURST,
            base_damage=28.0,
            stamina_cost=25.0,
            cooldown=4.5,
            range_radius=70.0,
            knockback_force=120.0,
            description="360 degree spin slicing all surrounding targets."
        ),

        # Magic Spells
        "flame_burst": AttackProfile(
            id="flame_burst",
            name="Flame Burst",
            damage_type=DamageType.FIRE,
            shape=AttackShape.PROJECTILE,
            base_damage=25.0,
            mana_cost=15.0,
            cooldown=1.2,
            range_radius=400.0,
            projectile_speed=380.0,
            status_effect="BURN",
            status_duration=4.0,
            description="Hurls a searing fireball that sets foes ablaze."
        ),
        "frost_nova": AttackProfile(
            id="frost_nova",
            name="Frost Nova",
            damage_type=DamageType.FROST,
            shape=AttackShape.RADIAL_BURST,
            base_damage=16.0,
            mana_cost=22.0,
            cooldown=6.0,
            range_radius=110.0,
            status_effect="FREEZE",
            status_duration=2.5,
            description="Radial blast of absolute zero freezing enemies in place."
        ),
        "arcane_missile": AttackProfile(
            id="arcane_missile",
            name="Arcane Missile",
            damage_type=DamageType.ARCANE,
            shape=AttackShape.PROJECTILE,
            base_damage=14.0,
            mana_cost=8.0,
            cooldown=0.6,
            range_radius=450.0,
            projectile_speed=420.0,
            pierce_count=1,
            description="Fast penetrating bolt of concentrated astral mana."
        ),

        # Enemy Attacks
        "goblin_stab": AttackProfile(
            id="goblin_stab",
            name="Rusty Dagger Thrust",
            damage_type=DamageType.PHYSICAL,
            shape=AttackShape.MELEE_ARC,
            base_damage=10.0,
            cooldown=1.0,
            range_radius=32.0,
            arc_degrees=60.0,
            knockback_force=40.0
        ),
        "skeleton_arrow": AttackProfile(
            id="skeleton_arrow",
            name="Bone Arrow",
            damage_type=DamageType.PHYSICAL,
            shape=AttackShape.PROJECTILE,
            base_damage=12.0,
            cooldown=1.8,
            range_radius=350.0,
            projectile_speed=320.0
        ),
        "boss_void_slam": AttackProfile(
            id="boss_void_slam",
            name="Abyssal Rupture",
            damage_type=DamageType.ARCANE,
            shape=AttackShape.RADIAL_BURST,
            base_damage=45.0,
            cooldown=8.0,
            range_radius=160.0,
            knockback_force=280.0,
            status_effect="STUN",
            status_duration=1.5
        ),
    }

    @classmethod
    def get(cls, profile_id: str) -> Optional[AttackProfile]:
        return cls._profiles.get(profile_id)
