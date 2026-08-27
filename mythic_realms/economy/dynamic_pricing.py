"""
Mythic Realms - Dynamic Pricing & Market Mechanics
===================================================
Calculates buy/sell pricing factoring in item rarity, regional scarcity,
and faction reputation standings.
"""

from mythic_realms.inventory.item import Item, ItemRarity
from mythic_realms.npcs.reputation import Faction, StandingTier


class DynamicPricing:
    """Calculates market exchange prices for transactions."""

    @staticmethod
    def calculate_buy_price(
        item: Item,
        reputation_multiplier: float = 1.0,
        region_inflation_multiplier: float = 1.0
    ) -> int:
        """Cost for player to purchase item from a merchant."""
        base = float(item.gold_value)
        final_price = base * reputation_multiplier * region_inflation_multiplier
        return max(1, int(round(final_price)))

    @staticmethod
    def calculate_sell_price(
        item: Item,
        reputation_multiplier: float = 1.0
    ) -> int:
        """Gold awarded to player for selling item to a merchant (base 45% liquidation value)."""
        base = float(item.gold_value) * 0.45
        # Higher reputation gives bonus sell profit (inverting discount factor)
        standing_bonus = 1.0 + max(0.0, 1.0 - reputation_multiplier) * 0.5
        final_price = base * standing_bonus
        return max(1, int(round(final_price)))
