"""
Mythic Realms - Consumables & Potions
=====================================
Healing draughts, stamina elixirs, and temporary enhancement scrolls.
"""

from dataclasses import dataclass
from typing import Optional

from mythic_realms.entities.character import Character
from mythic_realms.inventory.item import Item, ItemCategory, ItemRarity


@dataclass
class Consumable(Item):
    restore_health: float = 0.0
    restore_stamina: float = 0.0
    restore_mana: float = 0.0
    buff_effect_id: Optional[str] = None
    buff_duration: float = 0.0

    def __post_init__(self):
        self.category = ItemCategory.CONSUMABLE
        self.max_stack = 20

    def use(self, user: Character) -> bool:
        """Apply restorative or buff effects to user."""
        if not user.is_alive:
            return False

        if self.restore_health > 0:
            user.stats.heal(self.restore_health)
        if self.restore_stamina > 0:
            user.stats.current_stamina = min(
                user.stats.get_stat(user.stats.base_stats.get(None, 100)), # type: ignore
                user.stats.current_stamina + self.restore_stamina
            )
        if self.restore_mana > 0:
            user.stats.current_mana = min(
                user.stats.get_stat(user.stats.base_stats.get(None, 100)), # type: ignore
                user.stats.current_mana + self.restore_mana
            )

        return True
