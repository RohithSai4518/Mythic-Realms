"""
Automated Tests - Inventory, Crafting, Economy, Dialogue & Quests
=================================================================
"""

import pytest

from mythic_realms.crafting.crafting_manager import CraftingManager
from mythic_realms.crafting.crafting_station import CraftingStationType
from mythic_realms.dialogue.dialogue_manager import DialogueManager
from mythic_realms.economy.currency import Wallet
from mythic_realms.economy.economy_manager import EconomyManager
from mythic_realms.inventory.container import InventoryContainer
from mythic_realms.inventory.equipment import EquipSlot, Equipment
from mythic_realms.inventory.equipment_slots import EquipmentLoadout
from mythic_realms.inventory.item_database import ItemDatabase
from mythic_realms.npcs.reputation import ReputationManager
from mythic_realms.player.player import Player
from mythic_realms.quests.quest_log import QuestLog
from mythic_realms.quests.quest_tracker import QuestTracker


class TestInventoryAndEquipment:
    def test_stacking_and_equipping(self):
        inv = InventoryContainer(capacity=10)
        iron = ItemDatabase.get_item("item_iron_ore")
        assert iron is not None

        # Add 30 iron ore (max stack 50) -> fits in 1 slot
        overflow = inv.add_item(iron, 30)
        assert overflow == 0
        assert inv.count_item("item_iron_ore") == 30

        # Equip weapon
        player = Player("Hero")
        loadout = EquipmentLoadout(player.stats)
        sword = ItemDatabase.get_item("iron_shortsword")
        assert sword is not None

        loadout.equip(sword) # type: ignore
        assert loadout.get_equipped(EquipSlot.MAIN_HAND) == sword


class TestCraftingAndEconomy:
    def test_crafting_execution(self):
        inv = InventoryContainer(capacity=10)
        crafting = CraftingManager(inv)

        # Give materials
        iron = ItemDatabase.get_item("item_iron_ore")
        inv.add_item(iron, 10) # type: ignore

        # Craft Iron Shortsword (requires 4 iron ore at FORGE)
        ok = crafting.craft("recipe_iron_shortsword", CraftingStationType.BLACKSMITH_FORGE, player_level=1)
        assert ok
        assert inv.count_item("item_iron_ore") == 6
        assert inv.count_item("iron_shortsword") == 1

    def test_merchant_trade(self):
        inv = InventoryContainer(capacity=10)
        wallet = Wallet(gold=200)
        rep = ReputationManager()
        economy = EconomyManager(wallet, inv, rep)

        # Buy minor healing potion from Moira
        ok = economy.buy_item_from_merchant("merchant_moira", "minor_healing_potion", quantity=2)
        assert ok
        assert inv.count_item("minor_healing_potion") == 2
        assert wallet.gold < 200


class TestQuestsAndDialogue:
    def test_quest_progression(self):
        log = QuestLog()
        tracker = QuestTracker(log)

        ok = log.start_quest("main_01_gathering_storm")
        assert ok
        active_q = log.get_active_quest("main_01_gathering_storm")
        assert active_q is not None

        # Simulate killing 5 goblins
        from mythic_realms.core.events import EntityDiedEvent, EventBus
        bus = EventBus.get_instance()
        for _ in range(5):
            bus.dispatch(EntityDiedEvent(entity_id="Goblin Skirmisher", killer_id="player"))

        # Stage 0 should be completed and advanced to stage 1 (talk to cedric)
        assert active_q.current_stage_index == 1

        # Simulate talking to Cedric
        tracker.talk_to_npc("npc_cedric")
        # Quest should be complete
        assert "main_01_gathering_storm" in log.completed_quests
