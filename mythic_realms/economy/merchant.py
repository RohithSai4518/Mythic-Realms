"""
Mythic Realms - Merchant Entity & Shop Inventory
================================================
Merchants stocking inventory, managing gold balances, and offering trade.
"""

from typing import Dict, List, Optional

from mythic_realms.inventory.container import InventoryContainer
from mythic_realms.inventory.item import Item
from mythic_realms.inventory.item_database import ItemDatabase
from mythic_realms.npcs.reputation import Faction


class Merchant:
    """NPC Shopkeeper entity with dynamic inventory stock and trade capabilities."""
    def __init__(self, id: str, name: str, faction: Faction, gold_balance: int = 500):
        self.id = id
        self.name = name
        self.faction = faction
        self.gold_balance = gold_balance
        self.inventory = InventoryContainer(capacity=40, max_weight=500.0)

    def restock(self, item_ids_with_counts: Dict[str, int]) -> None:
        """Populate or refresh merchant shop stock."""
        for i_id, count in item_ids_with_counts.items():
            item = ItemDatabase.get_item(i_id)
            if item:
                self.inventory.add_item(item, count)


class MerchantCatalogue:
    """Preconfigured shopkeepers across the open world."""
    _merchants: Dict[str, Merchant] = {}

    @classmethod
    def get_merchant(cls, merchant_id: str) -> Optional[Merchant]:
        if not cls._merchants:
            cls._init_merchants()
        return cls._merchants.get(merchant_id)

    @classmethod
    def _init_merchants(cls) -> None:
        # Blacksmith Torren Shop
        torren = Merchant("merchant_torren", "Torren's Armory", Faction.VALE_SETTLERS, gold_balance=800)
        torren.restock({
            "iron_shortsword": 3,
            "iron_plate_armor": 2,
            "steel_shield": 2,
            "item_iron_ore": 15,
        })
        cls._merchants[torren.id] = torren

        # Herbalist Moira Shop
        moira = Merchant("merchant_moira", "Moira's Apothecary", Faction.FOREST_KEEPERS, gold_balance=600)
        moira.restock({
            "minor_healing_potion": 10,
            "major_healing_potion": 3,
            "stamina_draught": 6,
            "mana_flask": 4,
            "item_moonlit_moss": 8,
        })
        cls._merchants[moira.id] = moira
