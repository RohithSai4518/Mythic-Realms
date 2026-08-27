"""
Mythic Realms - Merchant Trading Post & Skill Tree Screen
=========================================================
Merchant shop trading, item buying/selling, and visual talent tree constellation.
"""

from typing import Any, Dict, List, Optional

from mythic_realms.core.scenes.scene import Scene
from mythic_realms.economy.merchant import Merchant
from mythic_realms.inventory.item import Item
from mythic_realms.player.skill_tree import SkillNode, SkillTree


class MerchantScreen(Scene):
    def __init__(self, scene_id: str = "screen_merchant"):
        super().__init__(scene_id, "Town Merchant Bazaar")
        self.is_transparent = True
        self.merchant: Optional[Merchant] = None
        self.player_ref: Optional[Any] = None
        self.is_buying_mode: bool = True # True = Buy from merchant, False = Sell bag items
        self.selected_item_idx: int = 0

    def on_enter(self, **kwargs: Any) -> None:
        super().on_enter(**kwargs)
        self.merchant = kwargs.get("merchant")
        self.player_ref = kwargs.get("player")
        self.selected_item_idx = 0

    def get_display_items(self) -> List[Any]:
        if self.is_buying_mode:
            return self.merchant.wares if self.merchant else []
        else:
            return self.player_ref.inventory.get_all_items() if self.player_ref and hasattr(self.player_ref, "inventory") else []

    def handle_input(self, action: str, data: Any = None) -> bool:
        items = self.get_display_items()
        if action == "TOGGLE_TAB":
            self.is_buying_mode = not self.is_buying_mode
            self.selected_item_idx = 0
            return True
        elif action == "NAV_DOWN" and items:
            self.selected_item_idx = (self.selected_item_idx + 1) % len(items)
            return True
        elif action == "NAV_UP" and items:
            self.selected_item_idx = (self.selected_item_idx - 1) % len(items)
            return True
        elif action == "CONFIRM_TRANSACTION" and items and self.merchant and self.player_ref:
            if self.is_buying_mode:
                item_id = items[self.selected_item_idx].id
                self.merchant.buy_item(item_id, self.player_ref)
            else:
                item_id = items[self.selected_item_idx].id
                self.merchant.sell_item(item_id, self.player_ref)
            return True
        return False

    def update(self, dt: float) -> None:
        super().update(dt)

    def render(self, renderer: Any) -> None:
        pass


class SkillTreeScreen(Scene):
    def __init__(self, scene_id: str = "screen_skill_tree"):
        super().__init__(scene_id, "Talents & Skill Constellation")
        self.is_transparent = True
        self.selected_node_idx: int = 0
        self.player_ref: Optional[Any] = None

    def on_enter(self, **kwargs: Any) -> None:
        super().on_enter(**kwargs)
        self.player_ref = kwargs.get("player")
        self.selected_node_idx = 0

    def get_skill_nodes(self) -> List[SkillNode]:
        if not self.player_ref or not hasattr(self.player_ref, "skill_tree"):
            return []
        return list(self.player_ref.skill_tree.nodes.values())

    def handle_input(self, action: str, data: Any = None) -> bool:
        nodes = self.get_skill_nodes()
        if not nodes:
            return False

        if action == "NAV_DOWN":
            self.selected_node_idx = (self.selected_node_idx + 1) % len(nodes)
            return True
        elif action == "NAV_UP":
            self.selected_node_idx = (self.selected_node_idx - 1) % len(nodes)
            return True
        elif action == "UNLOCK_TALENT":
            node = nodes[self.selected_node_idx]
            if self.player_ref and hasattr(self.player_ref, "skill_tree"):
                self.player_ref.skill_tree.unlock_node(node.id, self.player_ref)
            return True
        return False

    def update(self, dt: float) -> None:
        super().update(dt)

    def render(self, renderer: Any) -> None:
        pass
