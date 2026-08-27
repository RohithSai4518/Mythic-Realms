"""
Mythic Realms - Combat Analytics & DPS Monitor
==============================================
Records damage output, DPS calculations, critical strike ratios, and battle recaps.
"""

from collections import deque
from dataclasses import dataclass, field
import time
from typing import Deque, Dict, List, Optional

from mythic_realms.combat.damage import DamageType


@dataclass
class CombatLogEntry:
    timestamp: float
    source_name: str
    target_name: str
    amount: float
    damage_type: DamageType
    is_critical: bool
    is_mitigated: bool


class CombatAnalytics:
    def __init__(self, history_seconds: float = 10.0):
        self.history_seconds = history_seconds
        self.log_entries: Deque[CombatLogEntry] = deque(maxlen=200)
        self.total_damage_dealt: float = 0.0
        self.total_damage_taken: float = 0.0
        self.critical_hits_count: int = 0
        self.total_hits_count: int = 0

    def record_hit(
        self,
        source_name: str,
        target_name: str,
        amount: float,
        damage_type: DamageType,
        is_critical: bool = False,
        is_mitigated: bool = False
    ) -> None:
        now = time.perf_counter()
        entry = CombatLogEntry(now, source_name, target_name, amount, damage_type, is_critical, is_mitigated)
        self.log_entries.append(entry)
        self.total_damage_dealt += amount
        self.total_hits_count += 1
        if is_critical:
            self.critical_hits_count += 1

    def calculate_current_dps(self) -> float:
        if not self.log_entries:
            return 0.0

        now = time.perf_counter()
        recent_damage = sum(
            e.amount for e in self.log_entries
            if (now - e.timestamp) <= self.history_seconds
        )
        return recent_damage / self.history_seconds

    @property
    def critical_hit_rate(self) -> float:
        return (self.critical_hits_count / self.total_hits_count) if self.total_hits_count > 0 else 0.0
