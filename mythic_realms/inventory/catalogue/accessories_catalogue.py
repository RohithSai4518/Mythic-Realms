"""
Mythic Realms - Rings, Amulets, Relics & Trinkets
=================================================
Magical jewelry enhancing critical strike, elemental resistance, and cooldown reduction.
"""

from typing import List

from mythic_realms.entities.stats import StatModifier, StatType
from mythic_realms.inventory.equipment import EquipSlot, Equipment
from mythic_realms.inventory.item import ItemCategory, ItemRarity


class AccessoriesCatalogue:
    @staticmethod
    def get_all_accessories() -> List[Equipment]:
        return [
            Equipment(id="amulet_wardens_heart", name="Heart of the Grove Amulet", description="Pulsing wooden amulet.", category=ItemCategory.ACCESSORY, rarity=ItemRarity.RARE, slot=EquipSlot.AMULET, gold_value=280, stat_modifiers=[StatModifier("mod_hp", StatType.MAX_HEALTH, flat_bonus=50.0)]),
            Equipment(id="ring_ruby_blaze", name="Ring of the Molten Pyre", description="+15% Fire Damage.", category=ItemCategory.ACCESSORY, rarity=ItemRarity.RARE, slot=EquipSlot.RING_1, gold_value=320, stat_modifiers=[StatModifier("mod_fire", StatType.MAGIC_ATTACK, flat_bonus=15.0)]),
            Equipment(id="ring_frost_ward", name="Ring of the Permafrost", description="+25% Frost Resistance.", category=ItemCategory.ACCESSORY, rarity=ItemRarity.RARE, slot=EquipSlot.RING_2, gold_value=320, stat_modifiers=[StatModifier("mod_frost_res", StatType.RESIST_FROST, flat_bonus=0.25)]),
            Equipment(id="ring_shadow_step", name="Band of the Unseen Stalker", description="+8% Critical Strike Chance.", category=ItemCategory.ACCESSORY, rarity=ItemRarity.EPIC, slot=EquipSlot.RING_1, gold_value=650, stat_modifiers=[StatModifier("mod_crit", StatType.CRITICAL_CHANCE, flat_bonus=0.08)]),
            Equipment(id="amulet_astral_ascension", name="Amulet of Astral Ascension", description="Relic of the Celestial High Luminary.", category=ItemCategory.ACCESSORY, rarity=ItemRarity.ASTRAL, slot=EquipSlot.AMULET, gold_value=2400, stat_modifiers=[StatModifier("mod_all", StatType.MAX_HEALTH, flat_bonus=120.0), StatModifier("mod_cdr", StatType.COOLDOWN_REDUCTION, flat_bonus=0.15)]),
        ]
