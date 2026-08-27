"""
Mythic Realms - NPC Daily Schedules & Routines
==============================================
Time-based movement and activity routines for non-player characters.
"""

from dataclasses import dataclass
from enum import Enum, auto
from typing import List, Optional

from mythic_realms.math_2d.vector2 import Vector2


class ActivityType(str, Enum):
    IDLE = "IDLE"
    WANDERING = "WANDERING"
    TENDING_SHOP = "TENDING_SHOP"
    WORKING = "WORKING"
    SLEEPING = "SLEEPING"
    PATROLLING = "PATROLLING"


@dataclass
class ScheduleEntry:
    start_hour: int
    end_hour: int
    activity: ActivityType
    target_location: Vector2
    facing_direction: str = "DOWN"


class NPCSchedule:
    """Manages 24-hour daily timeline for an NPC."""
    def __init__(self):
        self.entries: List[ScheduleEntry] = []

    def add_entry(self, entry: ScheduleEntry) -> "NPCSchedule":
        self.entries.append(entry)
        return self

    def get_current_entry(self, hour: int) -> Optional[ScheduleEntry]:
        for entry in self.entries:
            if entry.start_hour <= entry.end_hour:
                if entry.start_hour <= hour < entry.end_hour:
                    return entry
            else:
                # Wraps past midnight (e.g. 22:00 to 06:00)
                if hour >= entry.start_hour or hour < entry.end_hour:
                    return entry
        return self.entries[0] if self.entries else None
