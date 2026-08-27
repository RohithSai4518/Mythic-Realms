"""
Mythic Realms - World NPC Registry
==================================
Instantiates key storyline characters, village elders, master craftsmen, and sages.
"""

from typing import Dict, List, Optional

from mythic_realms.math_2d.vector2 import Vector2
from mythic_realms.npcs.npc import NPC
from mythic_realms.npcs.reputation import Faction


class NPCRegistry:
    """Catalogue and factory for world NPCs across the 8 regions."""
    _npcs: Dict[str, NPC] = {}

    @classmethod
    def get_npc(cls, npc_id: str) -> Optional[NPC]:
        if not cls._npcs:
            cls._init_npcs()
        return cls._npcs.get(npc_id)

    @classmethod
    def get_all_npcs(cls) -> List[NPC]:
        if not cls._npcs:
            cls._init_npcs()
        return list(cls._npcs.values())

    @classmethod
    def _init_npcs(cls) -> None:
        # 1. Elder Cedric (Oakhaven Village Elder / Main Quest Giver)
        cedric = NPC(
            name="Elder Cedric",
            occupation="Village Elder",
            faction=Faction.VALE_SETTLERS,
            dialogue_tree_id="dialogue_cedric_intro"
        )
        cedric.id = "npc_cedric"
        cedric.transform.position = Vector2(400, 320)
        cls._npcs[cedric.id] = cedric

        # 2. Blacksmith Torren (Weapons & Armor Master)
        torren = NPC(
            name="Blacksmith Torren",
            occupation="Master Blacksmith",
            faction=Faction.VALE_SETTLERS,
            dialogue_tree_id="dialogue_torren",
            merchant_id="merchant_torren"
        )
        torren.id = "npc_torren"
        torren.transform.position = Vector2(480, 320)
        cls._npcs[torren.id] = torren

        # 3. Herbalist Moira (Potions & Alchemy)
        moira = NPC(
            name="Herbalist Moira",
            occupation="Alchemist",
            faction=Faction.FOREST_KEEPERS,
            dialogue_tree_id="dialogue_moira",
            merchant_id="merchant_moira"
        )
        moira.id = "npc_moira"
        moira.transform.position = Vector2(320, 320)
        cls._npcs[moira.id] = moira

        # 4. Scout Lyra (Whispering Woods Ranger)
        lyra = NPC(
            name="Scout Lyra",
            occupation="Ranger",
            faction=Faction.FOREST_KEEPERS,
            dialogue_tree_id="dialogue_lyra"
        )
        lyra.id = "npc_lyra"
        lyra.transform.position = Vector2(300, 200)
        cls._npcs[lyra.id] = lyra

        # 5. Archmage Kaelen (Astral Sage)
        kaelen = NPC(
            name="Archmage Kaelen",
            occupation="Astral Conclave Sage",
            faction=Faction.ASTRAL_CONCLAVE,
            dialogue_tree_id="dialogue_kaelen"
        )
        kaelen.id = "npc_kaelen"
        kaelen.transform.position = Vector2(600, 200)
        cls._npcs[kaelen.id] = kaelen
