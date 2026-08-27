"""
Mythic Realms - Game State Serializer
=====================================
Serializes and deserializes the full game state: Player, Stats, Inventory,
Equipment, Quests, World, and Wallet.
"""

from typing import Any, Dict

from mythic_realms.economy.currency import Wallet
from mythic_realms.entities.stats import CharacterStats, StatType
from mythic_realms.inventory.container import InventoryContainer, ItemStack
from mythic_realms.inventory.equipment import EquipSlot, Equipment
from mythic_realms.inventory.equipment_slots import EquipmentLoadout
from mythic_realms.inventory.item_database import ItemDatabase
from mythic_realms.player.player import Player
from mythic_realms.quests.quest_log import QuestLog
from mythic_realms.world.world import World


class GameStateSerializer:
    """Converts living game objects into JSON-compatible dictionaries and vice-versa."""

    @staticmethod
    def serialize(
        player: Player,
        inventory: InventoryContainer,
        equipment: EquipmentLoadout,
        quest_log: QuestLog,
        world: World,
        wallet: Wallet
    ) -> Dict[str, Any]:
        """Convert complete game state into structured dictionary."""
        # 1. Player & Stats
        player_data = {
            "name": player.name,
            "level": player.progression.level,
            "xp": player.progression.current_xp,
            "total_xp": player.progression.total_xp_earned,
            "unallocated_stat_points": player.progression.unallocated_stat_points,
            "unallocated_skill_points": player.progression.unallocated_skill_points,
            "position": [player.transform.position.x, player.transform.position.y],
            "base_stats": {st.value: val for st, val in player.stats.base_stats.items()},
            "skills": {k: node.current_rank for k, node in player.skill_tree.skills.items()},
        }

        # 2. Inventory
        inventory_data = []
        for slot in inventory.slots:
            if slot is not None:
                inventory_data.append({"item_id": slot.item.id, "quantity": slot.quantity})
            else:
                inventory_data.append(None)

        # 3. Equipment
        equipment_data = {}
        for slot_enum, item in equipment.equipped.items():
            if item is not None:
                equipment_data[slot_enum.value] = item.id

        # 4. Quests
        quest_data = {
            "active": {
                qid: {
                    "stage_index": q.current_stage_index,
                    "objectives": [obj.current_count for obj in (q.current_stage.objectives if q.current_stage else [])]
                }
                for qid, q in quest_log.active_quests.items()
            },
            "completed": list(quest_log.completed_quests.keys()),
            "tracked_quest_id": quest_log.tracked_quest_id,
        }

        # 5. World & Economy
        world_data = {
            "current_region_id": world.current_region_id,
            "time_seconds": world.environment.time_seconds,
            "weather": world.environment.current_weather.value,
        }

        wallet_data = {
            "gold": wallet.gold,
            "astral_shards": wallet.astral_shards,
        }

        return {
            "player": player_data,
            "inventory": inventory_data,
            "equipment": equipment_data,
            "quests": quest_data,
            "world": world_data,
            "wallet": wallet_data,
        }

    @staticmethod
    def deserialize(
        data: Dict[str, Any],
        player: Player,
        inventory: InventoryContainer,
        equipment: EquipmentLoadout,
        quest_log: QuestLog,
        world: World,
        wallet: Wallet
    ) -> None:
        """Populate live objects from deserialized dictionary."""
        # 1. Restore Player
        p_data = data.get("player", {})
        player.name = p_data.get("name", player.name)
        player.progression.level = p_data.get("level", 1)
        player.progression.current_xp = p_data.get("xp", 0)
        player.progression.total_xp_earned = p_data.get("total_xp", 0)
        player.progression.unallocated_stat_points = p_data.get("unallocated_stat_points", 0)
        player.progression.unallocated_skill_points = p_data.get("unallocated_skill_points", 0)

        pos = p_data.get("position", [400, 400])
        from mythic_realms.math_2d.vector2 import Vector2
        player.transform.position = Vector2(pos[0], pos[1])

        # Base Stats
        base_stats = p_data.get("base_stats", {})
        for st_str, val in base_stats.items():
            try:
                st_enum = StatType(st_str)
                player.stats.base_stats[st_enum] = float(val)
            except ValueError:
                pass
        player.stats.current_health = player.stats.get_stat(StatType.MAX_HEALTH)
        player.stats.current_stamina = player.stats.get_stat(StatType.MAX_STAMINA)
        player.stats.current_mana = player.stats.get_stat(StatType.MAX_MANA)

        # Skill ranks
        skills_data = p_data.get("skills", {})
        for skid, rank in skills_data.items():
            if skid in player.skill_tree.skills:
                player.skill_tree.skills[skid].current_rank = rank

        # 2. Restore Inventory
        inv_data = data.get("inventory", [])
        inventory.slots = [None for _ in range(inventory.capacity)]
        for i, s_info in enumerate(inv_data):
            if i < inventory.capacity and s_info:
                item = ItemDatabase.get_item(s_info["item_id"])
                if item:
                    inventory.slots[i] = ItemStack(item=item, quantity=s_info["quantity"])

        # 3. Restore Equipment
        eq_data = data.get("equipment", {})
        for slot_str, item_id in eq_data.items():
            item = ItemDatabase.get_item(item_id)
            if item and isinstance(item, Equipment):
                equipment.equip(item)

        # 4. Restore Quests
        q_data = data.get("quests", {})
        quest_log.active_quests.clear()
        quest_log.completed_quests.clear()

        for qid in q_data.get("completed", []):
            quest_log.start_quest(qid)
            quest_log.complete_quest(qid)

        for qid, q_info in q_data.get("active", {}).items():
            if quest_log.start_quest(qid):
                q = quest_log.get_active_quest(qid)
                if q:
                    q.current_stage_index = q_info.get("stage_index", 0)
                    if q.current_stage:
                        obj_counts = q_info.get("objectives", [])
                        for idx, count in enumerate(obj_counts):
                            if idx < len(q.current_stage.objectives):
                                q.current_stage.objectives[idx].current_count = count

        quest_log.tracked_quest_id = q_data.get("tracked_quest_id")

        # 5. Restore World & Wallet
        w_data = data.get("world", {})
        region_id = w_data.get("current_region_id", "oakhaven_vale")
        world.load_region(region_id)
        world.environment.time_seconds = w_data.get("time_seconds", 8.0 * 3600.0)

        wal_data = data.get("wallet", {})
        wallet.gold = wal_data.get("gold", 100)
        wallet.astral_shards = wal_data.get("astral_shards", 0)
