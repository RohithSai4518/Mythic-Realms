"""
Mythic Realms - Armor, Consumables & Crafting Materials
========================================================
Comprehensive equipment sets, potions, scrolls, and raw crafting materials.
"""

from typing import List

from mythic_realms.entities.stats import StatModifier, StatType
from mythic_realms.inventory.consumable import Consumable
from mythic_realms.inventory.equipment import EquipSlot, Equipment
from mythic_realms.inventory.item import Item, ItemCategory, ItemRarity


class ArmorCatalogue:
    @staticmethod
    def get_all_armor() -> List[Equipment]:
        return [
            Equipment(id="cloth_robe", name="Apprentice Linen Robe", description="Basic robes.", category=ItemCategory.ARMOR, rarity=ItemRarity.COMMON, slot=EquipSlot.CHESTPLATE, armor_rating=5.0, magic_power=8.0, gold_value=15),
            Equipment(id="leather_tunic", name="Cured Leather Jerkin", description="Light armor.", category=ItemCategory.ARMOR, rarity=ItemRarity.COMMON, slot=EquipSlot.CHESTPLATE, armor_rating=12.0, gold_value=35),
            Equipment(id="iron_plate_armor", name="Forged Iron Cuirass", description="Heavy armor.", category=ItemCategory.ARMOR, rarity=ItemRarity.COMMON, slot=EquipSlot.CHESTPLATE, armor_rating=25.0, gold_value=80),
            Equipment(id="hunters_cloak", name="Woodland Ranger Cloak", description="Camouflaged cloak.", category=ItemCategory.ARMOR, rarity=ItemRarity.UNCOMMON, slot=EquipSlot.CHESTPLATE, armor_rating=18.0, gold_value=120),
            Equipment(id="steel_full_plate", name="Citadel Knight Armor", description="Heavy steel plate.", category=ItemCategory.ARMOR, rarity=ItemRarity.RARE, slot=EquipSlot.CHESTPLATE, armor_rating=42.0, gold_value=350),
            Equipment(id="shadow_stalker_vest", name="Shadowstalker Leather", description="Silent boots and vest.", category=ItemCategory.ARMOR, rarity=ItemRarity.RARE, slot=EquipSlot.CHESTPLATE, armor_rating=28.0, gold_value=320),
            Equipment(id="astral_aegis_chest", name="Astral Weave Robes", description="Celestial cosmic ward.", category=ItemCategory.ARMOR, rarity=ItemRarity.ASTRAL, slot=EquipSlot.CHESTPLATE, armor_rating=55.0, magic_power=45.0, gold_value=2200),
            Equipment(id="iron_shield", name="Reinforced Iron Kite Shield", description="Sturdy shield.", category=ItemCategory.SHIELD, rarity=ItemRarity.COMMON, slot=EquipSlot.OFF_HAND, armor_rating=16.0, gold_value=40),
            Equipment(id="steel_shield", name="Tempered Tower Shield", description="Heavy tower shield.", category=ItemCategory.SHIELD, rarity=ItemRarity.RARE, slot=EquipSlot.OFF_HAND, armor_rating=35.0, gold_value=220),
            Equipment(id="glacial_aegis", name="Glacial Bulwark Shield", description="Freezes attackers on block.", category=ItemCategory.SHIELD, rarity=ItemRarity.EPIC, slot=EquipSlot.OFF_HAND, armor_rating=48.0, gold_value=650),
        ]


class ConsumablesCatalogue:
    @staticmethod
    def get_all_consumables() -> List[Consumable]:
        return [
            Consumable(id="minor_healing_potion", name="Minor Vitality Draught", description="Restores 40 Health.", category=ItemCategory.CONSUMABLE, rarity=ItemRarity.COMMON, restore_health=40.0, gold_value=10),
            Consumable(id="major_healing_potion", name="Major Vitality Draught", description="Restores 120 Health.", category=ItemCategory.CONSUMABLE, rarity=ItemRarity.RARE, restore_health=120.0, gold_value=35),
            Consumable(id="minor_mana_potion", name="Lesser Arcane Elixir", description="Restores 35 Mana.", category=ItemCategory.CONSUMABLE, rarity=ItemRarity.COMMON, restore_mana=35.0, gold_value=12),
            Consumable(id="major_mana_potion", name="Greater Arcane Elixir", description="Restores 100 Mana.", category=ItemCategory.CONSUMABLE, rarity=ItemRarity.RARE, restore_mana=100.0, gold_value=40),
            Consumable(id="elixir_berserker", name="Draught of the Raging Bull", description="+25% Physical Attack for 30s.", category=ItemCategory.CONSUMABLE, rarity=ItemRarity.RARE, buff_effect_id="buff_berserk", buff_duration=30.0, gold_value=60),
            Consumable(id="potion_invisibility", name="Potion of Phasing Shadows", description="Invisible for 15s.", category=ItemCategory.CONSUMABLE, rarity=ItemRarity.EPIC, buff_effect_id="buff_invisibility", buff_duration=15.0, gold_value=120),
        ]


class MaterialsCatalogue:
    @staticmethod
    def get_all_materials() -> List[Item]:
        return [
            Item(id="item_iron_ore", name="Raw Iron Ore", description="Smeltable iron chunks.", category=ItemCategory.MATERIAL, rarity=ItemRarity.COMMON, max_stack=99, gold_value=4),
            Item(id="item_steel_ingot", name="Refined Steel Ingot", description="Tempered steel bar.", category=ItemCategory.MATERIAL, rarity=ItemRarity.UNCOMMON, max_stack=99, gold_value=15),
            Item(id="item_mithril_ore", name="Mithril Ore", description="Luminous blue ore.", category=ItemCategory.MATERIAL, rarity=ItemRarity.RARE, max_stack=50, gold_value=45),
            Item(id="item_astral_ingot", name="Astral Star-Metal", description="Forged from fallen meteors.", category=ItemCategory.MATERIAL, rarity=ItemRarity.ASTRAL, max_stack=20, gold_value=250),
            Item(id="item_oak_wood", name="Oak Lumber", description="Sturdy timber.", category=ItemCategory.MATERIAL, rarity=ItemRarity.COMMON, max_stack=99, gold_value=2),
            Item(id="item_elder_wood", name="Ancient Elderwood", description="Heartwood from magical groves.", category=ItemCategory.MATERIAL, rarity=ItemRarity.RARE, max_stack=50, gold_value=30),
            Item(id="item_leather_scraps", name="Cured Leather Scraps", description="Beast hide strips.", category=ItemCategory.MATERIAL, rarity=ItemRarity.COMMON, max_stack=99, gold_value=3),
            Item(id="item_frost_crystal", name="Glacial Frost Shard", description="Sub-zero elemental crystal.", category=ItemCategory.MATERIAL, rarity=ItemRarity.RARE, max_stack=50, gold_value=35),
            Item(id="item_fire_essence", name="Molten Fire Core", description="Pulsing elemental flame.", category=ItemCategory.MATERIAL, rarity=ItemRarity.RARE, max_stack=50, gold_value=35),
            Item(id="item_shadow_essence", name="Vial of Shadow Miasma", description="Dark energy extracted from void beasts.", category=ItemCategory.MATERIAL, rarity=ItemRarity.RARE, max_stack=50, gold_value=40),
            Item(id="item_celestial_dust", name="Cosmic Stardust", description="Fine sparkling astral dust.", category=ItemCategory.MATERIAL, rarity=ItemRarity.EPIC, max_stack=99, gold_value=80),
            Item(id="item_kingsbloom", name="Kingsbloom Flower", description="Rare golden medicinal herb.", category=ItemCategory.MATERIAL, rarity=ItemRarity.UNCOMMON, max_stack=99, gold_value=8),
            Item(id="item_moonlit_moss", name="Moonlit Luminescent Moss", description="Glows gently in the dark.", category=ItemCategory.MATERIAL, rarity=ItemRarity.UNCOMMON, max_stack=99, gold_value=10),
            Item(id="item_ruby", name="Cut Flawless Ruby", description="Socketable attack power gem.", category=ItemCategory.MATERIAL, rarity=ItemRarity.RARE, max_stack=20, gold_value=100),
            Item(id="item_sapphire", name="Cut Flawless Sapphire", description="Socketable mana & frost gem.", category=ItemCategory.MATERIAL, rarity=ItemRarity.RARE, max_stack=20, gold_value=100),
            Item(id="item_diamond", name="Brilliant Diamond", description="Socketable all-stat gem.", category=ItemCategory.MATERIAL, rarity=ItemRarity.EPIC, max_stack=20, gold_value=300),
            Item(id="item_leather_strips", name="Tanned Leather Strips", description="Braided leather cord for weapon hilts.", category=ItemCategory.MATERIAL, rarity=ItemRarity.COMMON, max_stack=99, gold_value=5),
            Item(id="item_coal", name="Smelting Coal", description="High-heat coal for metallurgical forges.", category=ItemCategory.MATERIAL, rarity=ItemRarity.COMMON, max_stack=99, gold_value=3),
            Item(id="item_venom_gland", name="Spider Venom Sac", description="Potent neurotoxic venom gland.", category=ItemCategory.MATERIAL, rarity=ItemRarity.UNCOMMON, max_stack=50, gold_value=15),
            Item(id="item_refined_leather", name="Refined Heavy Leather", description="Tough cured hide for master armor.", category=ItemCategory.MATERIAL, rarity=ItemRarity.RARE, max_stack=50, gold_value=25),
            Item(id="item_cosmic_core", name="Cosmic Astral Core", description="Concentrated stellar singularity.", category=ItemCategory.MATERIAL, rarity=ItemRarity.ASTRAL, max_stack=10, gold_value=500),
        ]
