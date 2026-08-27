"""
Automated Tests - Save System, Checksums & Roundtrip Restoration
================================================================
"""

import os
from pathlib import Path
import pytest

from mythic_realms.economy.currency import Wallet
from mythic_realms.entities.entity_manager import EntityManager
from mythic_realms.entities.stats import StatType
from mythic_realms.inventory.container import InventoryContainer
from mythic_realms.inventory.equipment_slots import EquipmentLoadout
from mythic_realms.inventory.item_database import ItemDatabase
from mythic_realms.player.player import Player
from mythic_realms.quests.quest_log import QuestLog
from mythic_realms.save_system.save_manager import SaveManager
from mythic_realms.save_system.validator import SaveValidator
from mythic_realms.world.world import World


class TestSaveSystem:
    def test_save_and_load_roundtrip(self, tmp_path):
        save_mgr = SaveManager(save_dir=str(tmp_path))

        em = EntityManager()
        world = World(em)
        world.initialize()

        player = Player("SaveHero")
        player.progression.add_xp(500)
        player.progression.allocate_stat_point(StatType.STRENGTH, 2)

        inv = InventoryContainer(capacity=20)
        iron = ItemDatabase.get_item("item_iron_ore")
        if iron:
            inv.add_item(iron, 7)

        equipment = EquipmentLoadout(player.stats)
        quest_log = QuestLog()
        quest_log.start_quest("main_01_gathering_storm")
        wallet = Wallet(gold=450, astral_shards=3)

        # Save to slot 1
        ok = save_mgr.save_game(1, player, inv, equipment, quest_log, world, wallet)
        assert ok

        # Create fresh objects and load
        loaded_player = Player("NewHero")
        loaded_inv = InventoryContainer(capacity=20)
        loaded_eq = EquipmentLoadout(loaded_player.stats)
        loaded_ql = QuestLog()
        loaded_world = World(em)
        loaded_wallet = Wallet(gold=0)

        load_ok = save_mgr.load_game(1, loaded_player, loaded_inv, loaded_eq, loaded_ql, loaded_world, loaded_wallet)
        assert load_ok

        assert loaded_player.name == "SaveHero"
        assert loaded_player.progression.level == player.progression.level
        assert loaded_inv.count_item("item_iron_ore") == 7
        assert loaded_wallet.gold == 450
        assert loaded_wallet.astral_shards == 3
        assert "main_01_gathering_storm" in loaded_ql.active_quests
