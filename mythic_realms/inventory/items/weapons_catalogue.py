"""
Mythic Realms - Comprehensive Weapons Catalogue
================================================
25+ Unique RPG Weapons with distinct weapon types, scaling stats, and intrinsic perks.
"""

from typing import Dict, List

from mythic_realms.combat.damage import DamageType
from mythic_realms.entities.stats import StatModifier, StatType
from mythic_realms.inventory.equipment import EquipSlot, Equipment
from mythic_realms.inventory.item import ItemCategory, ItemRarity


class WeaponsCatalogue:
    @staticmethod
    def get_all_weapons() -> List[Equipment]:
        weapons = [
            # Swords & Daggers
            Equipment(id="rusty_shortsword", name="Rusty Militia Blade", description="Old iron shortsword.", category=ItemCategory.WEAPON, rarity=ItemRarity.COMMON, slot=EquipSlot.MAIN_HAND, attack_power=14.0, gold_value=15),
            Equipment(id="iron_broadsword", name="Forged Iron Broadsword", description="Standard infantry sword.", category=ItemCategory.WEAPON, rarity=ItemRarity.COMMON, slot=EquipSlot.MAIN_HAND, attack_power=22.0, gold_value=45),
            Equipment(id="steel_longsword", name="Tempered Steel Longsword", description="Balanced knightly blade.", category=ItemCategory.WEAPON, rarity=ItemRarity.UNCOMMON, slot=EquipSlot.MAIN_HAND, attack_power=34.0, gold_value=120),
            Equipment(id="shadow_dagger", name="Shadowfang Stiletto", description="Lethal assassin dagger with critical bonus.", category=ItemCategory.WEAPON, rarity=ItemRarity.RARE, slot=EquipSlot.MAIN_HAND, attack_power=28.0, gold_value=250, stat_modifiers=[StatModifier("mod_crit", StatType.CRITICAL_CHANCE, flat_bonus=0.08)]),
            Equipment(id="flame_tongue_blade", name="Flametongue Scimitar", description="Searing blade dealing bonus fire damage.", category=ItemCategory.WEAPON, rarity=ItemRarity.RARE, slot=EquipSlot.MAIN_HAND, attack_power=44.0, magic_power=15.0, gold_value=400),
            Equipment(id="mithril_rapier", name="Mithril Duelist Foil", description="Featherweight piercing rapier.", category=ItemCategory.WEAPON, rarity=ItemRarity.EPIC, slot=EquipSlot.MAIN_HAND, attack_power=58.0, gold_value=750),
            Equipment(id="astral_reaver", name="Astral Reaver Greatsword", description="Forged from celestial star-metal.", category=ItemCategory.WEAPON, rarity=ItemRarity.ASTRAL, slot=EquipSlot.MAIN_HAND, attack_power=95.0, magic_power=40.0, gold_value=2500),

            # Axes & Polearms
            Equipment(id="woodcutters_axe", name="Lumberjack Cleaver", description="Heavy wood chopping axe.", category=ItemCategory.WEAPON, rarity=ItemRarity.COMMON, slot=EquipSlot.MAIN_HAND, attack_power=18.0, gold_value=20),
            Equipment(id="battle_axe", name="Double-Bitted Battleaxe", description="Brutal weapon cleaving multiple foes.", category=ItemCategory.WEAPON, rarity=ItemRarity.UNCOMMON, slot=EquipSlot.MAIN_HAND, attack_power=38.0, gold_value=140),
            Equipment(id="berserker_greataxe", name="Dread Berserker Greataxe", description="Massive two-handed battleaxe.", category=ItemCategory.WEAPON, rarity=ItemRarity.EPIC, slot=EquipSlot.MAIN_HAND, attack_power=72.0, gold_value=850),
            Equipment(id="mithril_halberd", name="Mithril Poleaxe", description="Extended reach polearm.", category=ItemCategory.WEAPON, rarity=ItemRarity.EPIC, slot=EquipSlot.MAIN_HAND, attack_power=64.0, gold_value=720),

            # Staves & Wands
            Equipment(id="novice_staff", name="Apprentice Oak Wand", description="Focuses ambient magical energy.", category=ItemCategory.WEAPON, rarity=ItemRarity.COMMON, slot=EquipSlot.MAIN_HAND, attack_power=8.0, magic_power=20.0, gold_value=30),
            Equipment(id="pyromancer_staff", name="Searing Ember Staff", description="Channels blazing flame spells.", category=ItemCategory.WEAPON, rarity=ItemRarity.RARE, slot=EquipSlot.MAIN_HAND, attack_power=12.0, magic_power=45.0, gold_value=320),
            Equipment(id="frost_crystal_scepter", name="Glacial Scepter", description="Infuses frost nova burst spells.", category=ItemCategory.WEAPON, rarity=ItemRarity.RARE, slot=EquipSlot.MAIN_HAND, attack_power=10.0, magic_power=48.0, gold_value=350),
            Equipment(id="archon_astral_staff", name="Staff of the Archon Luminary", description="Ancient celestial cosmic catalyst.", category=ItemCategory.WEAPON, rarity=ItemRarity.ASTRAL, slot=EquipSlot.MAIN_HAND, attack_power=25.0, magic_power=92.0, gold_value=2800),

            # Bows & Crossbows
            Equipment(id="shortbow", name="Hunting Shortbow", description="Flexible yew hunting bow.", category=ItemCategory.WEAPON, rarity=ItemRarity.COMMON, slot=EquipSlot.MAIN_HAND, attack_power=16.0, gold_value=25),
            Equipment(id="composite_longbow", name="Recurve Longbow", description="High-tension precision bow.", category=ItemCategory.WEAPON, rarity=ItemRarity.UNCOMMON, slot=EquipSlot.MAIN_HAND, attack_power=30.0, gold_value=110),
            Equipment(id="sniper_crossbow", name="Heavy Iron Arbalest", description="High-penetration mechanical crossbow.", category=ItemCategory.WEAPON, rarity=ItemRarity.RARE, slot=EquipSlot.MAIN_HAND, attack_power=52.0, gold_value=380),
            Equipment(id="eagle_wind_bow", name="Gale Force Greatbow", description="Draws wind spirits into arrows.", category=ItemCategory.WEAPON, rarity=ItemRarity.EPIC, slot=EquipSlot.MAIN_HAND, attack_power=68.0, gold_value=900),
        ]
        return weapons
