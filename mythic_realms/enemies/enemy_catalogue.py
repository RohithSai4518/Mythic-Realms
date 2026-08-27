"""
Mythic Realms - Comprehensive Enemy Catalogue
=============================================
15 Standard Monsters, 5 Elite Affixes, and 5 Mini-Bosses across all 8 regions.
"""

from enum import Enum, auto
import random
from typing import Dict, List, Optional

from mythic_realms.combat.damage import DamageType
from mythic_realms.enemies.enemy import Enemy, EnemyTier
from mythic_realms.entities.stats import CharacterStats, StatModifier, StatType


class EliteAffix(str, Enum):
    VAMPIRIC = "Vampiric"         # Heals 25% of damage dealt
    MOLTEN = "Molten"             # Leaves fire trail & explodes on death
    FROST_SHIELD = "Frost Shield" # Freezes attackers on hit
    SWIFT = "Swift"               # +40% Movement & Attack Speed
    ARCANE_STORM = "Arcane Storm" # Periodically casts magic orbs


class EnemyCatalogue:
    """Creates fully configured monster instances across 8 regional tiers."""

    @staticmethod
    def create_monster(monster_id: str, is_elite: bool = False) -> Enemy:
        # Standard profiles
        profiles = {
            # Region 1: Oakhaven Vale
            "goblin_scout": {"name": "Goblin Scout", "hp": 65, "atk": 12, "spd": 190, "xp": 20, "gold": 5},
            "wild_boar": {"name": "Wild Forest Boar", "hp": 110, "atk": 16, "spd": 150, "xp": 30, "gold": 8},

            # Region 2: Whispering Woods
            "forest_spider": {"name": "Venomous Broodmother", "hp": 140, "atk": 22, "spd": 210, "xp": 45, "gold": 14},
            "corrupted_treant": {"name": "Corrupted Bark Ancient", "hp": 260, "atk": 28, "spd": 110, "xp": 70, "gold": 25},

            # Region 3: Sunken Mire
            "bog_lurker": {"name": "Sunken Mire Lurker", "hp": 220, "atk": 32, "spd": 160, "xp": 85, "gold": 30},
            "swamp_hag": {"name": "Mire Witch", "hp": 180, "atk": 38, "spd": 140, "xp": 100, "gold": 45},

            # Region 4: Frostpeak Crags
            "frost_wolf": {"name": "Frostpeak Alpha Wolf", "hp": 280, "atk": 44, "spd": 220, "xp": 130, "gold": 55},
            "ice_golem": {"name": "Glacial Colossus", "hp": 480, "atk": 52, "spd": 100, "xp": 180, "gold": 80},

            # Region 5: Cinderfall Dunes
            "sand_stalker": {"name": "Dune Scorpion", "hp": 340, "atk": 56, "spd": 200, "xp": 210, "gold": 90},
            "cinder_mummy": {"name": "Pyramid Guardian", "hp": 420, "atk": 62, "spd": 130, "xp": 250, "gold": 120},

            # Region 6: Underdeep Caverns
            "shadow_stalker": {"name": "Abyssal Shadowstalker", "hp": 490, "atk": 74, "spd": 230, "xp": 310, "gold": 150},
            "cavern_troll": {"name": "Deep Cave Troll", "hp": 750, "atk": 85, "spd": 120, "xp": 380, "gold": 200},

            # Region 7: Ironhold Citadel
            "iron_legionnaire": {"name": "Ironhold Armored Sentinel", "hp": 650, "atk": 90, "spd": 160, "xp": 450, "gold": 250},
            "dread_knight": {"name": "Dread Knight Champion", "hp": 820, "atk": 110, "spd": 180, "xp": 560, "gold": 320},

            # Region 8: Astral Crown
            "astral_construct": {"name": "Celestial Astral Construct", "hp": 980, "atk": 130, "spd": 190, "xp": 750, "gold": 500},
        }

        data = profiles.get(monster_id, profiles["goblin_scout"])
        tier = EnemyTier.ELITE if is_elite else EnemyTier.COMMON

        stats = CharacterStats()
        stats.base_stats[StatType.MAX_HEALTH] = data["hp"] * (1.8 if is_elite else 1.0)
        stats.current_health = stats.base_stats[StatType.MAX_HEALTH]
        stats.base_stats[StatType.PHYSICAL_ATTACK] = data["atk"] * (1.3 if is_elite else 1.0)
        stats.base_stats[StatType.MOVE_SPEED] = data["spd"] * (1.15 if is_elite else 1.0)

        name = data["name"]
        if is_elite:
            affix = random.choice(list(EliteAffix))
            name = f"{affix.value} {name}"

        enemy = Enemy(name=name, tier=tier, xp_reward=data["xp"] * (2 if is_elite else 1), gold_reward=data["gold"])
        enemy.stats = stats
        enemy.add_tag("enemy")
        if is_elite:
            enemy.add_tag("elite")
        return enemy
