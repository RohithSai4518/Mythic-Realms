"""
Mythic Realms - Master Economy & Transaction Processor
======================================================
Coordinates player transactions with merchants, applying reputation discounts
and updating inventory and wallet balances.
"""

from typing import Optional

from mythic_realms.core.events import EventBus, ItemCollectedEvent
from mythic_realms.economy.currency import Wallet
from mythic_realms.economy.dynamic_pricing import DynamicPricing
from mythic_realms.economy.merchant import Merchant, MerchantCatalogue
from mythic_realms.inventory.container import InventoryContainer
from mythic_realms.inventory.item_database import ItemDatabase
from mythic_realms.npcs.reputation import ReputationManager


class EconomyManager:
    """Processes buy and sell trade transactions between player and merchants."""
    def __init__(self, wallet: Wallet, inventory: InventoryContainer, reputation: ReputationManager):
        self.wallet = wallet
        self.inventory = inventory
        self.reputation = reputation
        self.event_bus = EventBus.get_instance()

    def buy_item_from_merchant(self, merchant_id: str, item_id: str, quantity: int = 1) -> bool:
        """Player purchases item from merchant."""
        merchant = MerchantCatalogue.get_merchant(merchant_id)
        if not merchant or merchant.inventory.count_item(item_id) < quantity:
            return False

        item = ItemDatabase.get_item(item_id)
        if not item:
            return False

        rep_multiplier = self.reputation.get_merchant_price_multiplier(merchant.faction)
        unit_price = DynamicPricing.calculate_buy_price(item, rep_multiplier)
        total_cost = unit_price * quantity

        # Wallet check
        if not self.wallet.deduct_gold(total_cost):
            return False

        # Transfer items
        merchant.inventory.remove_item(item_id, quantity)
        merchant.gold_balance += total_cost
        overflow = self.inventory.add_item(item, quantity)

        self.event_bus.dispatch(
            ItemCollectedEvent(
                item_id=item_id,
                quantity=quantity - overflow,
                collector_id="player"
            )
        )
        return True

    def sell_item_to_merchant(self, merchant_id: str, item_id: str, quantity: int = 1) -> bool:
        """Player sells item to merchant."""
        merchant = MerchantCatalogue.get_merchant(merchant_id)
        if not merchant or self.inventory.count_item(item_id) < quantity:
            return False

        item = ItemDatabase.get_item(item_id)
        if not item:
            return False

        rep_multiplier = self.reputation.get_merchant_price_multiplier(merchant.faction)
        unit_price = DynamicPricing.calculate_sell_price(item, rep_multiplier)
        total_payout = unit_price * quantity

        # Merchant balance check
        if merchant.gold_balance < total_payout:
            return False

        # Transfer items and gold
        self.inventory.remove_item(item_id, quantity)
        self.wallet.add_gold(total_payout)
        merchant.gold_balance -= total_payout
        merchant.inventory.add_item(item, quantity)
        return True
