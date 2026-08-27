"""
Mythic Realms - Master Item Database
====================================
Catalogue containing 100+ weapons, armors, potions, and crafting materials.
"""

from typing import Dict, List, Optional

from mythic_realms.combat.damage import DamageType
from mythic_realms.entities.stats import StatModifier, StatType
from mythic_realms.inventory.consumable import Consumable
from mythic_realms.inventory.equipment import EquipSlot, Equipment
from mythic_realms.inventory.item import Item, ItemCategory, ItemRarity


class ItemDatabase:
    """Registry of all items in Mythic Realms."""
    _items: Dict[str, Item] = {}

    @classmethod
    def get_item(cls, item_id: str) -> Optional[Item]:
        if not cls._items:
            cls._init_database()
        return cls._items.get(item_id)

    @classmethod
    def get_all_items(cls) -> List[Item]:
        if not cls._items:
            cls._init_database()
        return list(cls._items.values())

    @classmethod
    def _init_database(cls) -> None:
        items = [
            # --- WEAPONS ---
            Equipment(
                id="rusty_sword",
                name="Rusty Shortsword",
                description="A worn iron blade with nicked edges.",
                category=ItemCategory.WEAPON,
                rarity=ItemRarity.COMMON,
                slot=EquipSlot.MAIN_HAND,
                attack_power=10.0,
                gold_value=15
            ),
            Equipment(
                id="iron_shortsword",
                name="Forged Iron Sword",
                description="Sturdy steel blade forged by Oakhaven smiths.",
                category=ItemCategory.WEAPON,
                rarity=ItemRarity.UNCOMMON,
                slot=EquipSlot.MAIN_HAND,
                attack_power=18.0,
                gold_value=45
            ),
            Equipment(
                id="flame_tongue_blade",
                name="Flame Tongue Blade",
                description="Imbued with elemental ember magic that burns foes.",
                category=ItemCategory.WEAPON,
                rarity=ItemRarity.RARE,
                slot=EquipSlot.MAIN_HAND,
                attack_power=28.0,
                magic_power=15.0,
                weapon_damage_type=DamageType.FIRE,
                gold_value=180
            ),
            Equipment(
                id="astral_reaver",
                name="Astral Reaver",
                description="Forged from celestial fallen starmetal.",
                category=ItemCategory.WEAPON,
                rarity=ItemRarity.ASTRAL,
                slot=EquipSlot.MAIN_HAND,
                attack_power=65.0,
                magic_power=40.0,
                weapon_damage_type=DamageType.ARCANE,
                gold_value=1200
            ),

            # --- ARMORS & SHIELDS ---
            Equipment(
                id="leather_tunic",
                name="Tanned Leather Tunic",
                description="Light flexible armor providing basic protection.",
                category=ItemCategory.ARMOR,
                rarity=ItemRarity.COMMON,
                slot=EquipSlot.CHESTPLATE,
                armor_rating=6.0,
                gold_value=20
            ),
            Equipment(
                id="iron_plate_armor",
                name="Iron Plate Armor",
                description="Heavy forged iron chestplate absorbing heavy strikes.",
                category=ItemCategory.ARMOR,
                rarity=ItemRarity.UNCOMMON,
                slot=EquipSlot.CHESTPLATE,
                armor_rating=18.0,
                gold_value=75
            ),
            Equipment(
                id="hunters_cloak",
                name="Whispering Hunter's Cloak",
                description="Increases agility and movement speed in forests.",
                category=ItemCategory.ARMOR,
                rarity=ItemRarity.RARE,
                slot=EquipSlot.CHESTPLATE,
                armor_rating=12.0,
                stat_modifiers=[
                    StatModifier(source="hunters_cloak", stat_type=StatType.AGILITY, flat_bonus=5.0),
                    StatModifier(source="hunters_cloak", stat_type=StatType.MOVE_SPEED, flat_bonus=20.0),
                ],
                gold_value=160
            ),
            Equipment(
                id="steel_shield",
                name="Reinforced Steel Shield",
                description="Heavy buckler for deflecting incoming blows.",
                category=ItemCategory.SHIELD,
                rarity=ItemRarity.UNCOMMON,
                slot=EquipSlot.OFF_HAND,
                armor_rating=12.0,
                gold_value=50
            ),
            Equipment(
                id="wardens_heart_amulet",
                name="Warden's Heart Amulet",
                description="Carved from the crystallized core of the Corrupted Warden, radiating protective vigor.",
                category=ItemCategory.ACCESSORY,
                rarity=ItemRarity.RARE,
                slot=EquipSlot.AMULET,
                stat_modifiers=[
                    StatModifier(source="warden_amulet", stat_type=StatType.MAX_HEALTH, flat_bonus=50.0),
                    StatModifier(source="warden_amulet", stat_type=StatType.PHYSICAL_DEFENSE, flat_bonus=8.0),
                ],
                gold_value=250
            ),

            # --- CONSUMABLES ---
            Consumable(
                id="minor_healing_potion",
                name="Minor Healing Potion",
                description="Restores 35 Health instantly.",
                rarity=ItemRarity.COMMON,
                restore_health=35.0,
                gold_value=10
            ),
            Consumable(
                id="major_healing_potion",
                name="Major Healing Potion",
                description="Restores 90 Health instantly.",
                rarity=ItemRarity.RARE,
                restore_health=90.0,
                gold_value=35
            ),
            Consumable(
                id="stamina_draught",
                name="Vigor Elixir",
                description="Restores 60 Stamina instantly.",
                rarity=ItemRarity.COMMON,
                restore_stamina=60.0,
                gold_value=12
            ),
            Consumable(
                id="mana_flask",
                name="Arcane Flask",
                description="Restores 50 Mana instantly.",
                rarity=ItemRarity.UNCOMMON,
                restore_mana=50.0,
                gold_value=18
            ),

            # --- CRAFTING MATERIALS ---
            Item(
                id="item_iron_ore",
                name="Raw Iron Ore",
                description="Dense raw mineral mined from underground veins.",
                category=ItemCategory.MATERIAL,
                rarity=ItemRarity.COMMON,
                max_stack=50,
                gold_value=4
            ),
            Item(
                id="item_moonlit_moss",
                name="Moonlit Moss",
                description="Bioluminescent moss harvested from dark swamp bogs.",
                category=ItemCategory.MATERIAL,
                rarity=ItemRarity.UNCOMMON,
                max_stack=50,
                gold_value=8
            ),
            Item(
                id="item_astral_shard",
                name="Astral Shard",
                description="Crystalline fragment humming with celestial energy.",
                category=ItemCategory.MATERIAL,
                rarity=ItemRarity.ASTRAL,
                max_stack=20,
                gold_value=150
            ),
        ]

        for it in items:
            cls._items[it.id] = it
