"""
Mythic Realms - Character Class Archetypes
==========================================
Warrior, Paladin, Rogue, Mage, and Ranger class specifications.
"""

from typing import Dict, List

from mythic_realms.entities.stats import StatModifier, StatType
from mythic_realms.player.classes.character_class import CharacterClass, ClassPerk, ClassType, ResourceType


class WarriorClass(CharacterClass):
    def __init__(self):
        super().__init__(
            ClassType.WARRIOR,
            "Warrior",
            "Frontline juggernaut wielding heavy steel, excelling in physical defense and cleaving strikes."
        )
        self.primary_resource = ResourceType.RAGE
        self.stat_growth = {
            StatType.MAX_HEALTH: 25.0,
            StatType.STRENGTH: 3.5,
            StatType.ENDURANCE: 3.0,
            StatType.PHYSICAL_DEFENSE: 2.0,
        }
        self.innate_perks = [
            ClassPerk(
                name="Thick Hide",
                description="+10% Physical Defense and +40 Max Health",
                stat_modifiers=[
                    StatModifier("perk_thick_hide", StatType.PHYSICAL_DEFENSE, percent_multiplier=0.10),
                    StatModifier("perk_thick_hide", StatType.MAX_HEALTH, flat_bonus=40.0),
                ],
                unlocked_at_level=1
            ),
            ClassPerk(
                name="Unstoppable Force",
                description="+15% Physical Attack and immunity to minor staggers",
                stat_modifiers=[
                    StatModifier("perk_unstoppable", StatType.PHYSICAL_ATTACK, percent_multiplier=0.15),
                ],
                unlocked_at_level=10
            )
        ]

    def get_starting_abilities(self) -> List[str]:
        return ["slash", "whirlwind_cleave", "shield_slam"]

    def get_scaling_multipliers(self) -> Dict[StatType, float]:
        return {StatType.STRENGTH: 1.25, StatType.ENDURANCE: 1.20, StatType.AGILITY: 0.85}


class PaladinClass(CharacterClass):
    def __init__(self):
        super().__init__(
            ClassType.PALADIN,
            "Paladin",
            "Holy defender of the realm channeling celestial light to smite evil and mend wounds."
        )
        self.primary_resource = ResourceType.MANA
        self.stat_growth = {
            StatType.MAX_HEALTH: 22.0,
            StatType.MAX_MANA: 15.0,
            StatType.STRENGTH: 2.5,
            StatType.ARCANA: 2.5,
            StatType.ENDURANCE: 2.5,
        }
        self.innate_perks = [
            ClassPerk(
                name="Aura of Sanctity",
                description="+15% Magic Resistance and +1.5 HP Regen",
                stat_modifiers=[
                    StatModifier("perk_sanctity", StatType.RESIST_ARCANE, flat_bonus=0.15),
                ],
                unlocked_at_level=1
            )
        ]

    def get_starting_abilities(self) -> List[str]:
        return ["slash", "holy_smite", "lay_on_hands"]

    def get_scaling_multipliers(self) -> Dict[StatType, float]:
        return {StatType.STRENGTH: 1.10, StatType.ARCANA: 1.15, StatType.ENDURANCE: 1.15}


class RogueClass(CharacterClass):
    def __init__(self):
        super().__init__(
            ClassType.ROGUE,
            "Rogue",
            "Lethal shadow stalker dealing devastating critical strikes and evading enemy blows."
        )
        self.primary_resource = ResourceType.ENERGY
        self.stat_growth = {
            StatType.MAX_HEALTH: 14.0,
            StatType.AGILITY: 4.5,
            StatType.CRITICAL_CHANCE: 0.015,
            StatType.MOVE_SPEED: 2.5,
        }
        self.innate_perks = [
            ClassPerk(
                name="Shadow Affinity",
                description="+10% Move Speed and +10% Critical Strike Chance",
                stat_modifiers=[
                    StatModifier("perk_shadow_aff", StatType.CRITICAL_CHANCE, flat_bonus=0.10),
                    StatModifier("perk_shadow_aff", StatType.MOVE_SPEED, percent_multiplier=0.10),
                ],
                unlocked_at_level=1
            )
        ]

    def get_starting_abilities(self) -> List[str]:
        return ["slash", "shadow_step", "poison_blade"]

    def get_scaling_multipliers(self) -> Dict[StatType, float]:
        return {StatType.AGILITY: 1.40, StatType.CRITICAL_CHANCE: 1.30}


class MageClass(CharacterClass):
    def __init__(self):
        super().__init__(
            ClassType.MAGE,
            "Mage",
            "Master of elemental pyromancy, cryomancy, and cosmic arcane destruction."
        )
        self.primary_resource = ResourceType.MANA
        self.stat_growth = {
            StatType.MAX_HEALTH: 10.0,
            StatType.MAX_MANA: 35.0,
            StatType.ARCANA: 5.0,
            StatType.MAGIC_ATTACK: 4.0,
        }
        self.innate_perks = [
            ClassPerk(
                name="Arcane Concurrency",
                description="+25% Magic Power and +15% Cooldown Reduction",
                stat_modifiers=[
                    StatModifier("perk_arcane_conc", StatType.MAGIC_ATTACK, percent_multiplier=0.25),
                    StatModifier("perk_arcane_conc", StatType.COOLDOWN_REDUCTION, flat_bonus=0.15),
                ],
                unlocked_at_level=1
            )
        ]

    def get_starting_abilities(self) -> List[str]:
        return ["flame_burst", "frost_nova", "arcane_barrage"]

    def get_scaling_multipliers(self) -> Dict[StatType, float]:
        return {StatType.ARCANA: 1.50, StatType.MAGIC_ATTACK: 1.40}


class RangerClass(CharacterClass):
    def __init__(self):
        super().__init__(
            ClassType.RANGER,
            "Ranger",
            "Expert marksman and tracker wielding longbows, traps, and wilderness survival instincts."
        )
        self.primary_resource = ResourceType.FOCUS
        self.stat_growth = {
            StatType.MAX_HEALTH: 16.0,
            StatType.AGILITY: 3.5,
            StatType.STRENGTH: 2.0,
            StatType.MOVE_SPEED: 3.0,
        }
        self.innate_perks = [
            ClassPerk(
                name="Eagle Eye",
                description="+25% Ranged Projectile Velocity and +15% Attack Range",
                stat_modifiers=[
                    StatModifier("perk_eagle_eye", StatType.PHYSICAL_ATTACK, percent_multiplier=0.10),
                ],
                unlocked_at_level=1
            )
        ]

    def get_starting_abilities(self) -> List[str]:
        return ["piercing_arrow", "explosive_trap", "rapid_volley"]

    def get_scaling_multipliers(self) -> Dict[StatType, float]:
        return {StatType.AGILITY: 1.30, StatType.STRENGTH: 1.10}
