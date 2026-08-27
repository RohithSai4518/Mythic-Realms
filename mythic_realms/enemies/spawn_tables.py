"""
Mythic Realms - Dynamic Regional Spawn Tables & Encounters
===========================================================
Region spawn weighting, level scaling modifiers, and encounter generator.
"""

from dataclasses import dataclass
import random
from typing import Callable, Dict, List, Optional

from mythic_realms.combat.combat_manager import CombatManager
from mythic_realms.enemies.enemy import Enemy
from mythic_realms.enemies.enemy_types import EnemyFactory
from mythic_realms.math_2d.vector2 import Vector2


@dataclass
class SpawnEntry:
    factory_fn: Callable[[Optional[CombatManager]], Enemy]
    weight: int
    min_player_level: int = 1
    max_player_level: int = 50


class SpawnTable:
    """Manages weighted random spawning for an open-world region."""
    def __init__(self, region_id: str):
        self.region_id = region_id
        self.entries: List[SpawnEntry] = []

    def add_entry(self, factory_fn: Callable[[Optional[CombatManager]], Enemy], weight: int, min_lvl: int = 1, max_lvl: int = 50) -> None:
        self.entries.append(SpawnEntry(factory_fn, weight, min_lvl, max_lvl))

    def pick_random_enemy(self, player_level: int = 1, combat_mgr: Optional[CombatManager] = None) -> Optional[Enemy]:
        valid = [e for e in self.entries if e.min_player_level <= player_level <= e.max_player_level]
        if not valid:
            valid = self.entries
        if not valid:
            return None

        total_weight = sum(e.weight for e in valid)
        roll = random.randint(1, total_weight)
        cumulative = 0
        for entry in valid:
            cumulative += entry.weight
            if roll <= cumulative:
                return entry.factory_fn(combat_mgr)
        return valid[0].factory_fn(combat_mgr)


class RegionalSpawnRegistry:
    """Registry maintaining spawn tables for all 8 game regions."""
    _tables: Dict[str, SpawnTable] = {}

    @classmethod
    def get_table(cls, region_id: str) -> SpawnTable:
        if not cls._tables:
            cls._init_defaults()
        return cls._tables.get(region_id, cls._tables["oakhaven_vale"])

    @classmethod
    def _init_defaults(cls) -> None:
        # 1. Oakhaven Vale (Starting Region)
        t_oak = SpawnTable("oakhaven_vale")
        t_oak.add_entry(EnemyFactory.create_goblin_skirmisher, weight=70, min_lvl=1, max_lvl=10)
        t_oak.add_entry(EnemyFactory.create_skeleton_archer, weight=30, min_lvl=2, max_lvl=12)
        cls._tables["oakhaven_vale"] = t_oak

        # 2. Whispering Woods
        t_woods = SpawnTable("whispering_woods")
        t_woods.add_entry(EnemyFactory.create_corrupted_wolf, weight=50, min_lvl=3, max_lvl=20)
        t_woods.add_entry(EnemyFactory.create_goblin_skirmisher, weight=30, min_lvl=3, max_lvl=20)
        t_woods.add_entry(EnemyFactory.create_skeleton_archer, weight=20, min_lvl=5, max_lvl=20)
        cls._tables["whispering_woods"] = t_woods

        # 3. Sunken Mire
        t_mire = SpawnTable("sunken_mire")
        t_mire.add_entry(EnemyFactory.create_mire_lurker, weight=60, min_lvl=8, max_lvl=25)
        t_mire.add_entry(EnemyFactory.create_skeleton_archer, weight=40, min_lvl=8, max_lvl=25)
        cls._tables["sunken_mire"] = t_mire

        # 4. Frostpeak Crags
        t_frost = SpawnTable("frostpeak_crags")
        t_frost.add_entry(EnemyFactory.create_frost_elemental, weight=65, min_lvl=15, max_lvl=35)
        t_frost.add_entry(EnemyFactory.create_corrupted_wolf, weight=35, min_lvl=15, max_lvl=35)
        cls._tables["frostpeak_crags"] = t_frost

        # 5. Ironhold Citadel
        t_iron = SpawnTable("ironhold_citadel")
        t_iron.add_entry(EnemyFactory.create_iron_legionnaire, weight=70, min_lvl=25, max_lvl=45)
        t_iron.add_entry(EnemyFactory.create_skeleton_archer, weight=30, min_lvl=25, max_lvl=45)
        cls._tables["ironhold_citadel"] = t_iron

        # 6. Astral Crown
        t_astral = SpawnTable("astral_crown")
        t_astral.add_entry(EnemyFactory.create_astral_sentinel, weight=80, min_lvl=35, max_lvl=50)
        t_astral.add_entry(EnemyFactory.create_frost_elemental, weight=20, min_lvl=35, max_lvl=50)
        cls._tables["astral_crown"] = t_astral
