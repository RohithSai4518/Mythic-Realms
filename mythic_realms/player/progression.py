"""
Mythic Realms - Player Progression & Leveling System
===================================================
Formulaic experience curve, leveling mechanics, stat point awards,
and milestone rewards up to level 50.
"""

from dataclasses import dataclass, field
import math
from typing import Callable, Dict, List, Optional

from mythic_realms.entities.stats import CharacterStats, StatType


@dataclass
class LevelMilestone:
    level: int
    title: str
    bonus_stat_points: int
    bonus_skill_points: int
    unlock_description: str


class PlayerProgression:
    """Manages player XP, level, unallocated stat points, and skill points."""
    MAX_LEVEL = 50

    def __init__(self, stats: CharacterStats):
        self.stats = stats
        self.level: int = 1
        self.current_xp: int = 0
        self.total_xp_earned: int = 0
        self.unallocated_stat_points: int = 0
        self.unallocated_skill_points: int = 0
        self.milestones: Dict[int, LevelMilestone] = self._init_milestones()
        self.on_level_up_callbacks: List[Callable[[int], None]] = []

    def _init_milestones(self) -> Dict[int, LevelMilestone]:
        return {
            5: LevelMilestone(5, "Apprentice Adventurer", 5, 1, "Unlocked Secondary Hotbar Slot & Tier 2 Talents"),
            10: LevelMilestone(10, "Seasoned Wanderer", 8, 2, "Unlocked Fast Travel & Tier 3 Talents"),
            20: LevelMilestone(20, "Realm Defender", 12, 2, "Unlocked Elite Crafting & Tier 4 Talents"),
            30: LevelMilestone(30, "Hero of Aethelgard", 15, 3, "Unlocked Master Abilities & Tier 5 Talents"),
            40: LevelMilestone(40, "Ascendant Champion", 20, 3, "Unlocked Astral Gear Attunement"),
            50: LevelMilestone(50, "Mythic Legend", 30, 5, "Attained Maximum Power Cap & Grandmaster Aura"),
        }

    def xp_for_level(self, lvl: int) -> int:
        """
        Calculate total XP required to reach the NEXT level from `lvl`.
        Formula: Base 100 * (lvl ^ 1.85) + 50 * lvl
        """
        if lvl >= self.MAX_LEVEL:
            return 0
        return int(round(100.0 * math.pow(lvl, 1.85) + 50.0 * lvl))

    @property
    def xp_to_next_level(self) -> int:
        return self.xp_for_level(self.level)

    @property
    def xp_progress_fraction(self) -> float:
        req = self.xp_to_next_level
        if req <= 0:
            return 1.0
        return min(1.0, max(0.0, self.current_xp / req))

    def add_xp(self, amount: int) -> List[int]:
        """
        Award experience points to the player, handling multi-level jumps.
        Returns list of newly attained levels.
        """
        if amount <= 0 or self.level >= self.MAX_LEVEL:
            return []

        self.current_xp += amount
        self.total_xp_earned += amount
        levels_gained: List[int] = []

        while self.level < self.MAX_LEVEL and self.current_xp >= self.xp_to_next_level:
            self.current_xp -= self.xp_to_next_level
            self.level += 1
            levels_gained.append(self.level)
            self._apply_level_up_bonuses(self.level)

        if self.level >= self.MAX_LEVEL:
            self.current_xp = 0

        return levels_gained

    def _apply_level_up_bonuses(self, new_level: int) -> None:
        """Award baseline stat/skill points and check milestone bonuses."""
        # Standard rewards per level: +3 Stat Points, +1 Skill Point
        self.unallocated_stat_points += 3
        self.unallocated_skill_points += 1

        # Check milestones
        if new_level in self.milestones:
            m = self.milestones[new_level]
            self.unallocated_stat_points += m.bonus_stat_points
            self.unallocated_skill_points += m.bonus_skill_points

        # Increase base stats automatically on level up
        self.stats.base_stats[StatType.MAX_HEALTH] += 15.0
        self.stats.base_stats[StatType.MAX_STAMINA] += 5.0
        self.stats.base_stats[StatType.MAX_MANA] += 8.0
        self.stats.current_health = self.stats.get_stat(StatType.MAX_HEALTH)
        self.stats.current_stamina = self.stats.get_stat(StatType.MAX_STAMINA)
        self.stats.current_mana = self.stats.get_stat(StatType.MAX_MANA)

        for cb in self.on_level_up_callbacks:
            cb(new_level)

    def allocate_stat_point(self, stat_type: StatType, points: int = 1) -> bool:
        """Spend stat points to increase core attributes (Strength, Agility, Arcana, Endurance)."""
        valid_stats = (StatType.STRENGTH, StatType.AGILITY, StatType.ARCANA, StatType.ENDURANCE)
        if stat_type not in valid_stats:
            return False

        if self.unallocated_stat_points >= points and points > 0:
            self.unallocated_stat_points -= points
            self.stats.base_stats[stat_type] = self.stats.base_stats.get(stat_type, 10.0) + points
            return True
        return False
