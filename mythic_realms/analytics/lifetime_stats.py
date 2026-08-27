"""
Mythic Realms - Lifetime Statistics & Playtime Tracker
======================================================
Tracks cumulative player metrics: enemies defeated, gold spent, distance traveled,
dungeon clears, and death counters.
"""

from dataclasses import asdict, dataclass, field
import json
from pathlib import Path
from typing import Dict


@dataclass
class LifetimeStats:
    playtime_seconds: float = 0.0
    total_steps_walked: int = 0
    total_enemies_defeated: int = 0
    total_bosses_defeated: int = 0
    total_damage_dealt: float = 0.0
    total_damage_taken: float = 0.0
    total_gold_earned: int = 0
    total_gold_spent: int = 0
    total_items_crafted: int = 0
    total_quests_completed: int = 0
    total_deaths: int = 0
    regions_discovered_count: int = 1

    def update_playtime(self, dt: float) -> None:
        self.playtime_seconds += dt

    def to_dict(self) -> Dict:
        return asdict(self)

    def to_formatted_summary(self) -> Dict[str, str]:
        hours = int(self.playtime_seconds // 3600)
        mins = int((self.playtime_seconds % 3600) // 60)
        return {
            "Playtime": f"{hours}h {mins}m",
            "Enemies Defeated": f"{self.total_enemies_defeated:,}",
            "Bosses Slain": f"{self.total_bosses_defeated:,}",
            "Quests Completed": f"{self.total_quests_completed:,}",
            "Gold Earned": f"{self.total_gold_earned:,}g",
            "Items Crafted": f"{self.total_items_crafted:,}",
            "Player Deaths": f"{self.total_deaths:,}",
        }
