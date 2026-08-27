"""
Mythic Realms - Player Equipment Loadout
========================================
Manages equipped armor and weapons, recalculating stat modifiers on changes.
"""

from typing import Dict, List, Optional

from mythic_realms.entities.stats import CharacterStats, StatModifier, StatType
from mythic_realms.inventory.equipment import EquipSlot, Equipment

EquipmentSlot = EquipSlot


class EquipmentLoadout:
    """Manages active equipped items and synchronizes stat modifiers."""
    def __init__(self, stats: CharacterStats):
        self.stats = stats
        self.equipped: Dict[EquipSlot, Optional[Equipment]] = {slot: None for slot in EquipSlot}

    def equip(self, item: Equipment) -> Optional[Equipment]:
        """Equip item in designated slot. Returns previously equipped item if replaced."""
        old_item = self.unequip(item.slot)
        self.equipped[item.slot] = item

        # Apply flat power bonuses
        if item.attack_power > 0:
            self.stats.add_modifier(
                StatModifier(
                    source=f"equip_{item.slot.value}",
                    stat_type=StatType.PHYSICAL_ATTACK,
                    flat_bonus=item.attack_power
                )
            )
        if item.armor_rating > 0:
            self.stats.add_modifier(
                StatModifier(
                    source=f"equip_{item.slot.value}",
                    stat_type=StatType.PHYSICAL_DEFENSE,
                    flat_bonus=item.armor_rating
                )
            )
        if item.magic_power > 0:
            self.stats.add_modifier(
                StatModifier(
                    source=f"equip_{item.slot.value}",
                    stat_type=StatType.MAGIC_ATTACK,
                    flat_bonus=item.magic_power
                )
            )

        # Apply item stat modifiers
        for mod in item.stat_modifiers:
            self.stats.add_modifier(
                StatModifier(
                    source=f"equip_{item.slot.value}",
                    stat_type=mod.stat_type,
                    flat_bonus=mod.flat_bonus,
                    percent_multiplier=mod.percent_multiplier
                )
            )

        return old_item

    def unequip(self, slot: EquipSlot) -> Optional[Equipment]:
        """Unequip item from slot, stripping associated stat modifiers."""
        old = self.equipped.get(slot)
        if old is not None:
            self.stats.remove_modifiers_from_source(f"equip_{slot.value}")
            self.equipped[slot] = None
        return old

    def get_equipped(self, slot: EquipSlot) -> Optional[Equipment]:
        return self.equipped.get(slot)
