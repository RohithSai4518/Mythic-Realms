"""
Mythic Realms - Inventory Container
===================================
Grid inventory container supporting stack merging, sorting, and capacity limits.
"""

from dataclasses import dataclass
from typing import Dict, List, Optional

from mythic_realms.inventory.item import Item, ItemCategory, ItemRarity


@dataclass
class ItemStack:
    item: Item
    quantity: int = 1

    @property
    def is_full(self) -> bool:
        return self.quantity >= self.item.max_stack

    @property
    def total_weight(self) -> float:
        return self.item.weight * self.quantity


class InventoryContainer:
    """Inventory bag managing slots, weight, and stacking operations."""
    def __init__(self, capacity: int = 30, max_weight: float = 120.0):
        self.capacity = capacity
        self.max_weight = max_weight
        self.slots: List[Optional[ItemStack]] = [None for _ in range(capacity)]

    @property
    def current_weight(self) -> float:
        return sum(slot.total_weight for slot in self.slots if slot is not None)

    @property
    def is_overburdened(self) -> bool:
        return self.current_weight > self.max_weight

    def add_item(self, item: Item, quantity: int = 1) -> int:
        """Add item stack. Returns number of items that COULD NOT fit (0 = all added)."""
        remaining = quantity

        # 1. Try stacking into existing non-full slots
        if item.max_stack > 1:
            for slot in self.slots:
                if slot and slot.item.id == item.id and not slot.is_full:
                    can_add = item.max_stack - slot.quantity
                    to_add = min(remaining, can_add)
                    slot.quantity += to_add
                    remaining -= to_add
                    if remaining <= 0:
                        return 0

        # 2. Try placing into empty slots
        for i in range(len(self.slots)):
            if self.slots[i] is None:
                to_add = min(remaining, item.max_stack)
                self.slots[i] = ItemStack(item=item, quantity=to_add)
                remaining -= to_add
                if remaining <= 0:
                    return 0

        return remaining

    def remove_item(self, item_id: str, quantity: int = 1) -> int:
        """Remove quantity of item from inventory. Returns actual number removed."""
        remaining = quantity
        for i in range(len(self.slots)):
            slot = self.slots[i]
            if slot and slot.item.id == item_id:
                if slot.quantity <= remaining:
                    remaining -= slot.quantity
                    self.slots[i] = None
                else:
                    slot.quantity -= remaining
                    remaining = 0
                if remaining <= 0:
                    break

        return quantity - remaining

    def count_item(self, item_id: str) -> int:
        return sum(slot.quantity for slot in self.slots if slot and slot.item.id == item_id)

    def sort_by_category(self) -> None:
        """Pack and sort items by category and rarity."""
        items = [s for s in self.slots if s is not None]
        items.sort(key=lambda s: (s.item.category.value, s.item.rarity.value, s.item.name))
        self.slots = [None for _ in range(self.capacity)]
        for i, stack in enumerate(items):
            self.slots[i] = stack
