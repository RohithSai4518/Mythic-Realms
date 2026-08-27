"""
Mythic Realms - Multi-Tier Currency & Wallet
============================================
Tracks player liquid wealth across Gold and Astral Shard denominations.
"""

from dataclasses import dataclass


@dataclass
class Wallet:
    gold: int = 100
    astral_shards: int = 0

    def add_gold(self, amount: int) -> None:
        if amount > 0:
            self.gold += amount

    def deduct_gold(self, amount: int) -> bool:
        if 0 < amount <= self.gold:
            self.gold -= amount
            return True
        return False

    def add_shards(self, amount: int) -> None:
        if amount > 0:
            self.astral_shards += amount

    def deduct_shards(self, amount: int) -> bool:
        if 0 < amount <= self.astral_shards:
            self.astral_shards -= amount
            return True
        return False

    @property
    def formatted(self) -> str:
        return f"{self.gold}g | {self.astral_shards} shards"
