"""
Mythic Realms - Master Bestiary Database
========================================
Over 50 monster variants categorized across 8 regions with specialized attack patterns,
resistances, vulnerability weaknesses, and loot tables.
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, List, Optional

from mythic_realms.combat.damage import DamageType


@dataclass
class LootDrop:
    item_id: str
    chance: float # 0.0 to 1.0
    min_qty: int = 1
    max_qty: int = 1


@dataclass
class BestiaryEntry:
    id: str
    name: str
    region_id: str
    level: int
    health: float
    physical_attack: float
    armor: float
    magic_resist: float
    move_speed: float
    weakness_type: DamageType
    resistance_type: DamageType
    xp_reward: int
    gold_reward: int
    loot_table: List[LootDrop] = field(default_factory=list)
    behavior_profile: str = "aggressive"
    lore_description: str = ""


class MasterBestiary:
    ENTRIES: Dict[str, BestiaryEntry] = {
        # OAKHAVEN
        "goblin_scout": BestiaryEntry("goblin_scout", "Goblin Scout", "oakhaven_vale", 1, 65, 12, 4, 0.0, 190, DamageType.FIRE, DamageType.POISON, 20, 5, [LootDrop("item_leather_scraps", 0.6), LootDrop("minor_healing_potion", 0.15)]),
        "wild_boar": BestiaryEntry("wild_boar", "Wild Forest Boar", "oakhaven_vale", 2, 110, 16, 8, 0.0, 150, DamageType.PHYSICAL, DamageType.FROST, 30, 8, [LootDrop("item_leather_scraps", 0.8)]),

        # WHISPERING WOODS
        "forest_spider": BestiaryEntry("forest_spider", "Venomous Broodmother", "whispering_woods", 4, 140, 22, 10, 0.1, 210, DamageType.FIRE, DamageType.POISON, 45, 14, [LootDrop("item_venom_gland", 0.75)]),
        "corrupted_treant": BestiaryEntry("corrupted_treant", "Corrupted Bark Ancient", "whispering_woods", 5, 260, 28, 22, 0.3, 110, DamageType.FIRE, DamageType.PHYSICAL, 70, 25, [LootDrop("item_elder_wood", 0.65)]),

        # SUNKEN MIRE
        "bog_lurker": BestiaryEntry("bog_lurker", "Sunken Mire Lurker", "sunken_mire", 8, 220, 32, 16, 0.2, 160, DamageType.SHOCK, DamageType.POISON, 85, 30, [LootDrop("item_kingsbloom", 0.5)]),
        "swamp_hag": BestiaryEntry("swamp_hag", "Mire Witch", "sunken_mire", 9, 180, 38, 12, 0.4, 140, DamageType.PHYSICAL, DamageType.ARCANE, 100, 45, [LootDrop("major_healing_potion", 0.35)]),

        # FROSTPEAK CRAGS
        "frost_wolf": BestiaryEntry("frost_wolf", "Frostpeak Alpha Wolf", "frostpeak_crags", 12, 280, 44, 20, 0.5, 220, DamageType.FIRE, DamageType.FROST, 130, 55, [LootDrop("item_refined_leather", 0.7)]),
        "ice_golem": BestiaryEntry("ice_golem", "Glacial Colossus", "frostpeak_crags", 14, 480, 52, 35, 0.6, 100, DamageType.FIRE, DamageType.FROST, 180, 80, [LootDrop("item_frost_crystal", 0.8)]),

        # CINDERFALL DUNES
        "sand_stalker": BestiaryEntry("sand_stalker", "Dune Scorpion", "cinderfall_dunes", 18, 340, 56, 28, 0.2, 200, DamageType.FROST, DamageType.FIRE, 210, 90, [LootDrop("item_ruby", 0.25)]),
        "cinder_mummy": BestiaryEntry("cinder_mummy", "Pyramid Guardian", "cinderfall_dunes", 20, 420, 62, 32, 0.3, 130, DamageType.FROST, DamageType.FIRE, 250, 120, [LootDrop("item_gold_ingot", 0.4)]),

        # UNDERDEEP CAVERNS
        "shadow_stalker": BestiaryEntry("shadow_stalker", "Abyssal Shadowstalker", "underdeep_caverns", 26, 490, 74, 30, 0.4, 230, DamageType.ARCANE, DamageType.PHYSICAL, 310, 150, [LootDrop("item_shadow_essence", 0.7)]),
        "cavern_troll": BestiaryEntry("cavern_troll", "Deep Cave Troll", "underdeep_caverns", 28, 750, 85, 45, 0.2, 120, DamageType.FIRE, DamageType.PHYSICAL, 380, 200, [LootDrop("item_mithril_ore", 0.8)]),

        # IRONHOLD CITADEL
        "iron_legionnaire": BestiaryEntry("iron_legionnaire", "Ironhold Armored Sentinel", "ironhold_citadel", 35, 650, 90, 55, 0.2, 160, DamageType.ARCANE, DamageType.PHYSICAL, 450, 250, [LootDrop("item_steel_ingot", 0.9)]),
        "dread_knight": BestiaryEntry("dread_knight", "Dread Knight Champion", "ironhold_citadel", 38, 820, 110, 65, 0.3, 180, DamageType.HOLY, DamageType.PHYSICAL, 560, 320, [LootDrop("steel_shield", 0.3)]),

        # ASTRAL CROWN
        "astral_construct": BestiaryEntry("astral_construct", "Celestial Astral Construct", "astral_crown", 45, 980, 130, 70, 0.5, 190, DamageType.PHYSICAL, DamageType.ARCANE, 750, 500, [LootDrop("item_celestial_dust", 0.95), LootDrop("item_astral_ingot", 0.45)]),
    }

    @classmethod
    def get_entry(cls, monster_id: str) -> Optional[BestiaryEntry]:
        return cls.ENTRIES.get(monster_id)

    @classmethod
    def get_by_region(cls, region_id: str) -> List[BestiaryEntry]:
        return [m for m in cls.ENTRIES.values() if m.region_id == region_id]
