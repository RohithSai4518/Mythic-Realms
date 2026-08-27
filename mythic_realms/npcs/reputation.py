"""
Mythic Realms - Faction Reputation Matrix
=========================================
Tracks player standing across multiple world factions, modifying
merchant prices, NPC dialogue options, and guard hostility.
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Dict


class Faction(str, Enum):
    VALE_SETTLERS = "VALE_SETTLERS"
    FOREST_KEEPERS = "FOREST_KEEPERS"
    IRON_LEGION = "IRON_LEGION"
    ASTRAL_CONCLAVE = "ASTRAL_CONCLAVE"
    OUTLAWS = "OUTLAWS"


class StandingTier(str, Enum):
    HATED = "HATED"         # -3000: Attack on sight
    HOSTILE = "HOSTILE"     # -1000: Refuse dialogue / trade
    NEUTRAL = "NEUTRAL"     # 0: Standard interactions
    FRIENDLY = "FRIENDLY"   # +1000: 5% discount, bonus quests
    HONORED = "HONORED"     # +3000: 10% discount, rare wares
    EXALTED = "EXALTED"     # +6000: 20% discount, legendary blueprints


class ReputationManager:
    """Manages player reputation points across all factions."""
    def __init__(self):
        self._reputation: Dict[Faction, int] = {
            Faction.VALE_SETTLERS: 500,
            Faction.FOREST_KEEPERS: 0,
            Faction.IRON_LEGION: 0,
            Faction.ASTRAL_CONCLAVE: 0,
            Faction.OUTLAWS: -1500,
        }

    def get_reputation(self, faction: Faction) -> int:
        return self._reputation.get(faction, 0)

    def add_reputation(self, faction: Faction, amount: int) -> StandingTier:
        current = self.get_reputation(faction)
        new_val = max(-6000, min(6000, current + amount))
        self._reputation[faction] = new_val
        return self.get_standing_tier(faction)

    def get_standing_tier(self, faction: Faction) -> StandingTier:
        rep = self.get_reputation(faction)
        if rep >= 6000:
            return StandingTier.EXALTED
        elif rep >= 3000:
            return StandingTier.HONORED
        elif rep >= 1000:
            return StandingTier.FRIENDLY
        elif rep >= -500:
            return StandingTier.NEUTRAL
        elif rep >= -2000:
            return StandingTier.HOSTILE
        else:
            return StandingTier.HATED

    def get_merchant_price_multiplier(self, faction: Faction) -> float:
        tier = self.get_standing_tier(faction)
        multipliers = {
            StandingTier.EXALTED: 0.80,
            StandingTier.HONORED: 0.90,
            StandingTier.FRIENDLY: 0.95,
            StandingTier.NEUTRAL: 1.00,
            StandingTier.HOSTILE: 1.35,
            StandingTier.HATED: 2.00,
        }
        return multipliers.get(tier, 1.0)
