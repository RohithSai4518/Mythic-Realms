"""
Mythic Realms - Enemy Archetypes & Factory
==========================================
Factory functions creating balanced enemies for all 8 game regions.
"""

from typing import Dict, Optional

from mythic_realms.ai.ai_controller import AIArchetype
from mythic_realms.combat.combat_manager import CombatManager
from mythic_realms.enemies.enemy import Enemy, EnemyTier
from mythic_realms.entities.stats import CharacterStats, StatType


class EnemyFactory:
    """Instantiates and configures region-specific monsters with tailored attributes."""

    @staticmethod
    def create_goblin_skirmisher(combat_mgr: Optional[CombatManager] = None) -> Enemy:
        e = Enemy(name="Goblin Skirmisher", tier=EnemyTier.COMMON, xp_reward=20, gold_reward_min=2, gold_reward_max=6)
        e.stats.base_stats[StatType.MAX_HEALTH] = 45.0
        e.stats.base_stats[StatType.PHYSICAL_ATTACK] = 8.0
        e.stats.base_stats[StatType.PHYSICAL_DEFENSE] = 3.0
        e.stats.base_stats[StatType.MOVE_SPEED] = 160.0
        e.stats.current_health = 45.0
        if combat_mgr:
            e.setup_ai(combat_mgr, AIArchetype.MELEE_AGGRESSIVE)
            e.ai_controller.attack_ability_id = "goblin_stab"
        return e

    @staticmethod
    def create_skeleton_archer(combat_mgr: Optional[CombatManager] = None) -> Enemy:
        e = Enemy(name="Skeleton Archer", tier=EnemyTier.COMMON, xp_reward=35, gold_reward_min=4, gold_reward_max=10)
        e.stats.base_stats[StatType.MAX_HEALTH] = 40.0
        e.stats.base_stats[StatType.PHYSICAL_ATTACK] = 12.0
        e.stats.base_stats[StatType.PHYSICAL_DEFENSE] = 2.0
        e.stats.base_stats[StatType.MOVE_SPEED] = 130.0
        e.stats.current_health = 40.0
        if combat_mgr:
            e.setup_ai(combat_mgr, AIArchetype.RANGED_KITER)
            e.ai_controller.attack_ability_id = "skeleton_arrow"
            e.ai_controller.preferred_attack_range = 280.0
            e.ai_controller.kite_min_range = 140.0
        return e

    @staticmethod
    def create_corrupted_wolf(combat_mgr: Optional[CombatManager] = None) -> Enemy:
        e = Enemy(name="Corrupted Wolf", tier=EnemyTier.COMMON, xp_reward=40, gold_reward_min=1, gold_reward_max=5)
        e.stats.base_stats[StatType.MAX_HEALTH] = 60.0
        e.stats.base_stats[StatType.PHYSICAL_ATTACK] = 14.0
        e.stats.base_stats[StatType.MOVE_SPEED] = 210.0
        e.stats.current_health = 60.0
        if combat_mgr:
            e.setup_ai(combat_mgr, AIArchetype.MELEE_AGGRESSIVE)
            e.ai_controller.attack_ability_id = "slash"
        return e

    @staticmethod
    def create_mire_lurker(combat_mgr: Optional[CombatManager] = None) -> Enemy:
        e = Enemy(name="Mire Lurker", tier=EnemyTier.ELITE, xp_reward=75, gold_reward_min=10, gold_reward_max=22)
        e.stats.base_stats[StatType.MAX_HEALTH] = 140.0
        e.stats.base_stats[StatType.PHYSICAL_ATTACK] = 20.0
        e.stats.base_stats[StatType.PHYSICAL_DEFENSE] = 10.0
        e.stats.base_stats[StatType.RESIST_POISON] = 0.50
        e.stats.current_health = 140.0
        if combat_mgr:
            e.setup_ai(combat_mgr, AIArchetype.MELEE_AGGRESSIVE)
            e.ai_controller.attack_ability_id = "slash"
        return e

    @staticmethod
    def create_frost_elemental(combat_mgr: Optional[CombatManager] = None) -> Enemy:
        e = Enemy(name="Frost Elemental", tier=EnemyTier.ELITE, xp_reward=90, gold_reward_min=15, gold_reward_max=30)
        e.stats.base_stats[StatType.MAX_HEALTH] = 180.0
        e.stats.base_stats[StatType.MAGIC_ATTACK] = 24.0
        e.stats.base_stats[StatType.RESIST_FROST] = 0.80
        e.stats.base_stats[StatType.RESIST_FIRE] = -0.30
        e.stats.current_health = 180.0
        if combat_mgr:
            e.setup_ai(combat_mgr, AIArchetype.MELEE_AGGRESSIVE)
            e.ai_controller.attack_ability_id = "frost_nova"
        return e

    @staticmethod
    def create_iron_legionnaire(combat_mgr: Optional[CombatManager] = None) -> Enemy:
        e = Enemy(name="Iron Legionnaire", tier=EnemyTier.ELITE, xp_reward=120, gold_reward_min=25, gold_reward_max=50)
        e.stats.base_stats[StatType.MAX_HEALTH] = 260.0
        e.stats.base_stats[StatType.PHYSICAL_ATTACK] = 28.0
        e.stats.base_stats[StatType.PHYSICAL_DEFENSE] = 25.0
        e.stats.current_health = 260.0
        if combat_mgr:
            e.setup_ai(combat_mgr, AIArchetype.PATROL_GUARD)
            e.ai_controller.attack_ability_id = "heavy_strike"
        return e

    @staticmethod
    def create_astral_sentinel(combat_mgr: Optional[CombatManager] = None) -> Enemy:
        e = Enemy(name="Astral Sentinel", tier=EnemyTier.ELITE, xp_reward=160, gold_reward_min=40, gold_reward_max=80)
        e.stats.base_stats[StatType.MAX_HEALTH] = 320.0
        e.stats.base_stats[StatType.MAGIC_ATTACK] = 38.0
        e.stats.base_stats[StatType.MAGIC_DEFENSE] = 30.0
        e.stats.base_stats[StatType.RESIST_ARCANE] = 0.70
        e.stats.current_health = 320.0
        if combat_mgr:
            e.setup_ai(combat_mgr, AIArchetype.RANGED_KITER)
            e.ai_controller.attack_ability_id = "arcane_missile"
            e.ai_controller.preferred_attack_range = 300.0
        return e
