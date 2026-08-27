"""
Mythic Realms - Inventory & Equipment Paperdoll Screen
======================================================
Grid-based bag layout, equipment slots, item tooltips, and comparison inspector.
"""

from typing import Any, Dict, List, Optional

from mythic_realms.core.scenes.scene import Scene
from mythic_realms.inventory.container import InventoryContainer
from mythic_realms.inventory.equipment import Equipment
from mythic_realms.inventory.equipment_slots import EquipmentSlot
from mythic_realms.inventory.item import Item, ItemCategory, ItemRarity
from mythic_realms.math_2d.rect import Rect
from mythic_realms.math_2d.vector2 import Vector2


class InventoryScreen(Scene):
    def __init__(self, scene_id: str = "screen_inventory"):
        super().__init__(scene_id, "Inventory & Equipment")
        self.is_transparent = True
        self.selected_grid_idx: int = 0
        self.selected_equip_slot: Optional[EquipmentSlot] = None
        self.active_tab: ItemCategory = ItemCategory.ALL
        self.bag_columns: int = 6
        self.bag_rows: int = 5
        self.hovered_item: Optional[Item] = None
        self.player_ref: Optional[Any] = None

    def on_enter(self, **kwargs: Any) -> None:
        super().on_enter(**kwargs)
        self.player_ref = kwargs.get("player")
        self.selected_grid_idx = 0

    def get_filtered_items(self) -> List[Optional[Item]]:
        if not self.player_ref or not hasattr(self.player_ref, "inventory"):
            return []
        items = self.player_ref.inventory.get_all_items()
        if self.active_tab == ItemCategory.ALL:
            return items
        return [it for it in items if it and it.category == self.active_tab]

    def handle_input(self, action: str, data: Any = None) -> bool:
        if action == "NAV_RIGHT":
            self.selected_grid_idx = (self.selected_grid_idx + 1) % (self.bag_columns * self.bag_rows)
            return True
        elif action == "NAV_LEFT":
            self.selected_grid_idx = (self.selected_grid_idx - 1) % (self.bag_columns * self.bag_rows)
            return True
        elif action == "NAV_DOWN":
            self.selected_grid_idx = (self.selected_grid_idx + self.bag_columns) % (self.bag_columns * self.bag_rows)
            return True
        elif action == "NAV_UP":
            self.selected_grid_idx = (self.selected_grid_idx - self.bag_columns) % (self.bag_columns * self.bag_rows)
            return True
        elif action == "USE_ITEM":
            self._use_selected_item()
            return True
        elif action == "DROP_ITEM":
            self._drop_selected_item()
            return True
        return False

    def _use_selected_item(self) -> None:
        items = self.get_filtered_items()
        if 0 <= self.selected_grid_idx < len(items):
            item = items[self.selected_grid_idx]
            if item and self.player_ref:
                if isinstance(item, Equipment):
                    self.player_ref.equip_item(item)
                elif hasattr(item, "apply_effect"):
                    item.apply_effect(self.player_ref)

    def _drop_selected_item(self) -> None:
        items = self.get_filtered_items()
        if 0 <= self.selected_grid_idx < len(items):
            item = items[self.selected_grid_idx]
            if item and self.player_ref and hasattr(self.player_ref, "inventory"):
                self.player_ref.inventory.remove_item(item.id, 1)

    def update(self, dt: float) -> None:
        super().update(dt)

    def render(self, renderer: Any) -> None:
        pass
