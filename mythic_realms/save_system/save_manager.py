"""
Mythic Realms - Master Save & Load Manager
==========================================
Manages multi-slot saves (1-10), automatic backup generation (.bak),
checksum verification, and autosaves.
"""

import json
import os
from pathlib import Path
from typing import Any, Dict, List, Optional

from mythic_realms.core.errors import SaveLoadError
from mythic_realms.core.events import EventBus, SaveGameEvent
from mythic_realms.core.logger import LogChannel, log_error, log_info
from mythic_realms.economy.currency import Wallet
from mythic_realms.inventory.container import InventoryContainer
from mythic_realms.inventory.equipment_slots import EquipmentLoadout
from mythic_realms.player.player import Player
from mythic_realms.quests.quest_log import QuestLog
from mythic_realms.save_system.serializer import GameStateSerializer
from mythic_realms.save_system.validator import SaveValidator
from mythic_realms.world.world import World


class SaveManager:
    """Coordinates writing and reading encrypted/checksummed game saves."""
    def __init__(self, save_dir: str = "saves"):
        self.save_dir = Path(save_dir)
        self.save_dir.mkdir(parents=True, exist_ok=True)
        self.event_bus = EventBus.get_instance()

    def _get_slot_path(self, slot_id: int) -> Path:
        return self.save_dir / f"slot_{slot_id}.json"

    def _get_backup_path(self, slot_id: int) -> Path:
        return self.save_dir / f"slot_{slot_id}.json.bak"

    def save_game(
        self,
        slot_id: int,
        player: Player,
        inventory: InventoryContainer,
        equipment: EquipmentLoadout,
        quest_log: QuestLog,
        world: World,
        wallet: Wallet
    ) -> bool:
        """Serialize and persist game state to specified slot."""
        try:
            raw_data = GameStateSerializer.serialize(
                player, inventory, equipment, quest_log, world, wallet
            )
            envelope = SaveValidator.wrap_with_checksum(raw_data)

            slot_path = self._get_slot_path(slot_id)
            backup_path = self._get_backup_path(slot_id)

            # Backup previous save if exists
            if slot_path.exists():
                try:
                    slot_path.replace(backup_path)
                except Exception:
                    pass

            with open(slot_path, "w", encoding="utf-8") as f:
                json.dump(envelope, f, indent=2)

            log_info(LogChannel.SAVE, f"Game successfully saved to Slot {slot_id} ({slot_path})")
            self.event_bus.dispatch(
                SaveGameEvent(slot_id=slot_id, save_path=str(slot_path), success=True)
            )
            return True
        except Exception as e:
            log_error(LogChannel.SAVE, f"Failed to save game to Slot {slot_id}: {e}")
            return False

    def load_game(
        self,
        slot_id: int,
        player: Player,
        inventory: InventoryContainer,
        equipment: EquipmentLoadout,
        quest_log: QuestLog,
        world: World,
        wallet: Wallet
    ) -> bool:
        """Load and deserialize game state from specified slot."""
        slot_path = self._get_slot_path(slot_id)
        backup_path = self._get_backup_path(slot_id)

        target_file = slot_path if slot_path.exists() else backup_path
        if not target_file.exists():
            log_error(LogChannel.SAVE, f"No save file found for Slot {slot_id}")
            return False

        try:
            with open(target_file, "r", encoding="utf-8") as f:
                envelope = json.load(f)

            is_valid, data, reason = SaveValidator.verify_envelope(envelope)
            if not is_valid:
                log_error(LogChannel.SAVE, f"Corrupted save file in Slot {slot_id}: {reason}")
                # Try fallback backup
                if target_file == slot_path and backup_path.exists():
                    log_info(LogChannel.SAVE, "Attempting restoration from backup file...")
                    with open(backup_path, "r", encoding="utf-8") as bf:
                        envelope = json.load(bf)
                    is_valid, data, reason = SaveValidator.verify_envelope(envelope)
                    if not is_valid:
                        return False
                else:
                    return False

            if data:
                GameStateSerializer.deserialize(
                    data, player, inventory, equipment, quest_log, world, wallet
                )
                log_info(LogChannel.SAVE, f"Game successfully loaded from Slot {slot_id}")
                return True
            return False
        except Exception as e:
            log_error(LogChannel.SAVE, f"Exception during game load for Slot {slot_id}: {e}")
            return False

    def get_available_slots(self) -> List[int]:
        slots = []
        for i in range(1, 11):
            if self._get_slot_path(i).exists() or self._get_backup_path(i).exists():
                slots.append(i)
        return slots
