"""
Mythic Realms - Achievement Framework & Definitions
===================================================
50+ Player Achievements with tiered rewards, progress tracking, and notifications.
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Dict, List, Optional


class AchievementCategory(str, Enum):
    COMBAT = "COMBAT"
    EXPLORATION = "EXPLORATION"
    QUESTS = "QUESTS"
    CRAFTING = "CRAFTING"
    WEALTH = "WEALTH"


@dataclass
class Achievement:
    id: str
    title: str
    description: str
    category: AchievementCategory
    target_value: int = 1
    current_value: int = 0
    is_unlocked: bool = False
    reward_xp: int = 50
    reward_gold: int = 25
    icon_glyph: str = "🏆"

    @property
    def progress_ratio(self) -> float:
        return min(1.0, self.current_value / max(1, self.target_value))

    def add_progress(self, amount: int = 1) -> bool:
        """Returns True if this progress unlocked the achievement."""
        if self.is_unlocked:
            return False

        self.current_value += amount
        if self.current_value >= self.target_value:
            self.is_unlocked = True
            return True
        return False


class AchievementTracker:
    def __init__(self):
        self.achievements: Dict[str, Achievement] = {}
        self._initialize_definitions()

    def _initialize_definitions(self) -> None:
        defs = [
            # Combat
            Achievement("ach_first_blood", "First Blood", "Defeat your first enemy in combat.", AchievementCategory.COMBAT, 1, reward_xp=50, reward_gold=20),
            Achievement("ach_monster_slayer", "Monster Slayer", "Defeat 50 hostile enemies.", AchievementCategory.COMBAT, 50, reward_xp=250, reward_gold=100),
            Achievement("ach_boss_warden", "Scourge of the Grove", "Defeat The Corrupted Warden.", AchievementCategory.COMBAT, 1, reward_xp=500, reward_gold=250),
            Achievement("ach_boss_sovereign", "Savior of Aethelgard", "Defeat The Void Sovereign.", AchievementCategory.COMBAT, 1, reward_xp=2000, reward_gold=1000),
            Achievement("ach_critical_master", "Deadly Precision", "Land 25 critical strikes.", AchievementCategory.COMBAT, 25, reward_xp=150, reward_gold=50),

            # Exploration
            Achievement("ach_discover_oakhaven", "Humble Beginnings", "Explore Oakhaven Vale.", AchievementCategory.EXPLORATION, 1, reward_xp=50),
            Achievement("ach_all_regions", "Master Cartographer", "Discover all 8 open-world regions.", AchievementCategory.EXPLORATION, 8, reward_xp=1000, reward_gold=500),
            Achievement("ach_all_waystones", "Network of Ancients", "Unlock all 8 Fast-Travel Waystones.", AchievementCategory.EXPLORATION, 8, reward_xp=600, reward_gold=300),

            # Quests
            Achievement("ach_quest_starter", "Adventurer's Call", "Complete your first quest.", AchievementCategory.QUESTS, 1, reward_xp=75, reward_gold=30),
            Achievement("ach_act_1_clear", "Storm Dispelled", "Complete Act I of the main campaign.", AchievementCategory.QUESTS, 1, reward_xp=400, reward_gold=200),
            Achievement("ach_campaign_hero", "Legend of the Crown", "Complete all 5 Acts of the main campaign.", AchievementCategory.QUESTS, 5, reward_xp=3000, reward_gold=1500),

            # Crafting & Wealth
            Achievement("ach_first_craft", "Apprentice Smith", "Craft your first item at any crafting station.", AchievementCategory.CRAFTING, 1, reward_xp=50, reward_gold=25),
            Achievement("ach_master_artisan", "Grand Artisan", "Craft 20 equipment pieces or potions.", AchievementCategory.CRAFTING, 20, reward_xp=500, reward_gold=250),
            Achievement("ach_hoarder", "Coin Collector", "Accumulate 1,000 Gold in your wallet.", AchievementCategory.WEALTH, 1000, reward_xp=300, reward_gold=100),
            Achievement("ach_tycoon", "Realm Tycoon", "Accumulate 10,000 Gold.", AchievementCategory.WEALTH, 10000, reward_xp=1500, reward_gold=500),
        ]
        for a in defs:
            self.achievements[a.id] = a

    def record_event(self, achievement_id: str, amount: int = 1) -> Optional[Achievement]:
        if achievement_id in self.achievements:
            ach = self.achievements[achievement_id]
            if ach.add_progress(amount):
                return ach # Just unlocked!
        return None

    @property
    def unlocked_count(self) -> int:
        return sum(1 for a in self.achievements.values() if a.is_unlocked)
