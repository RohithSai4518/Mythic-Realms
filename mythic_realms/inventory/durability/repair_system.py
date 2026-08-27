"""
Mythic Realms - Item Comparison & Durability Repair Engine
==========================================================
Item comparison reporting stat deltas, durability loss, and blacksmith repair.
"""

from typing import Dict, Optional, Tuple

from mythic_realms.entities.stats import StatType
from mythic_realms.inventory.equipment import Equipment


class DurabilityRepairSystem:
    @staticmethod
    def calculate_repair_cost(gear: Equipment) -> int:
        if gear.durability >= gear.max_durability:
            return 0

        missing = gear.max_durability - gear.durability
        # Base 0.5 gold per missing durability point scaled by item gold value
        cost = int(missing * 0.5 * (gear.gold_value / 50.0))
        return max(1, cost)

    @classmethod
    def repair_item(cls, gear: Equipment, player_gold: int) -> Tuple[bool, int]:
        cost = cls.calculate_repair_cost(gear)
        if cost == 0:
            return (True, 0) # Already full

        if player_gold >= cost:
            gear.durability = gear.max_durability
            return (True, cost)
        return (False, cost)


class ItemComparer:
    @staticmethod
    def compare_equipment(equipped: Optional[Equipment], candidate: Equipment) -> Dict[str, float]:
        """Returns stat deltas (positive = upgrade, negative = downgrade)."""
        deltas: Dict[str, float] = {}

        cur_atk = equipped.attack_power if equipped else 0.0
        cur_arm = equipped.armor_rating if equipped else 0.0
        cur_mag = equipped.magic_power if equipped else 0.0

        deltas["attack_power"] = candidate.attack_power - cur_atk
        deltas["armor_rating"] = candidate.armor_rating - cur_arm
        deltas["magic_power"] = candidate.magic_power - cur_mag
        return deltas
