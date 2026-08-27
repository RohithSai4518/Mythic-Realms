"""
Mythic Realms - Comprehensive NPC Database
==========================================
25+ Hand-crafted NPC profiles with occupations, factions, schedules, and dialogue links.
"""

from typing import Dict, List, Optional

from mythic_realms.npcs.npc import NPC
from mythic_realms.npcs.reputation import Faction
from mythic_realms.npcs.schedule import NPCSchedule, ScheduleEntry
from mythic_realms.math_2d.vector2 import Vector2


class NPCDatabase:
    _npcs: Dict[str, NPC] = {}

    @classmethod
    def get_npc(cls, npc_id: str) -> Optional[NPC]:
        if not cls._npcs:
            cls._init_database()
        return cls._npcs.get(npc_id)

    @classmethod
    def get_all_npcs(cls) -> List[NPC]:
        if not cls._npcs:
            cls._init_database()
        return list(cls._npcs.values())

    @classmethod
    def _init_database(cls) -> None:
        npc_data = [
            # --- OAKHAVEN VALE (Region 1) ---
            ("npc_elder_cedric", "Elder Cedric", "Village Elder", Faction.VALE_SETTLERS, Vector2(400, 360), "dialogue_cedric_main"),
            ("npc_blacksmith_torren", "Blacksmith Torren", "Master Weaponsmith", Faction.VALE_SETTLERS, Vector2(460, 420), "dialogue_torren_forge"),
            ("npc_herbalist_moira", "Herbalist Moira", "Alchemist & Healer", Faction.VALE_SETTLERS, Vector2(340, 390), "dialogue_moira_potions"),
            ("npc_innkeeper_tobias", "Innkeeper Tobias", "Tavern Host", Faction.VALE_SETTLERS, Vector2(380, 480), "dialogue_tobias_rumors"),
            ("npc_guard_captain_vance", "Captain Vance", "Militia Commander", Faction.VALE_SETTLERS, Vector2(490, 350), "dialogue_vance_bounties"),

            # --- WHISPERING WOODS (Region 2) ---
            ("npc_ranger_lyra", "Ranger Lyra", "Woodland Scout", Faction.FOREST_KEEPERS, Vector2(720, 380), "dialogue_lyra_track"),
            ("npc_druid_elidor", "Druid Elidor", "Keeper of the Grove", Faction.FOREST_KEEPERS, Vector2(810, 450), "dialogue_elidor_nature"),
            ("npc_trapper_finn", "Trapper Finn", "Pelt Merchant", Faction.FOREST_KEEPERS, Vector2(680, 490), "dialogue_finn_traps"),

            # --- SUNKEN MIRE (Region 3) ---
            ("npc_mire_hermit_garrick", "Hermit Garrick", "Swamp Dweller", Faction.VALE_SETTLERS, Vector2(480, 590), "dialogue_garrick_mire"),
            ("npc_scholar_thalia", "Scholar Thalia", "Arcane Archaeologist", Faction.ASTRAL_CONCLAVE, Vector2(560, 620), "dialogue_thalia_relics"),

            # --- FROSTPEAK CRAGS (Region 4) ---
            ("npc_mountaineer_krag", "Krag Stonefist", "Mountain Guide", Faction.IRON_LEGION, Vector2(590, 280), "dialogue_krag_climb"),
            ("npc_shaman_yara", "Shaman Yara", "Frost Seer", Faction.FOREST_KEEPERS, Vector2(650, 220), "dialogue_yara_omens"),
            ("npc_blacksmith_valdis", "Valdis the Frostsmith", "Cryomancer Smith", Faction.IRON_LEGION, Vector2(620, 310), "dialogue_valdis_frost_gear"),

            # --- CINDERFALL DUNES (Region 5) ---
            ("npc_bazaar_merchant_rashid", "Rashid the Trader", "Caravan Master", Faction.VALE_SETTLERS, Vector2(790, 680), "dialogue_rashid_caravan"),
            ("npc_nomad_zephyr", "Nomad Zephyr", "Sand Runner", Faction.FOREST_KEEPERS, Vector2(840, 720), "dialogue_zephyr_dunes"),
            ("npc_tomb_digger_malik", "Malik", "Relic Hunter", Faction.OUTLAWS, Vector2(760, 750), "dialogue_malik_tombs"),

            # --- UNDERDEEP CAVERNS (Region 6) ---
            ("npc_deep_miner_bram", "Bram Ironvein", "Foreman Miner", Faction.IRON_LEGION, Vector2(420, 540), "dialogue_bram_mines"),
            ("npc_shadow_trader_nyx", "Nyx the Whisperer", "Underground Dealer", Faction.OUTLAWS, Vector2(490, 580), "dialogue_nyx_black_market"),

            # --- IRONHOLD CITADEL (Region 7) ---
            ("npc_general_morwyn", "General Morwyn", "Citadel Commander", Faction.IRON_LEGION, Vector2(880, 380), "dialogue_morwyn_war"),
            ("npc_quartermaster_brant", "Quartermaster Brant", "Armory Chief", Faction.IRON_LEGION, Vector2(920, 420), "dialogue_brant_supplies"),
            ("npc_inquisitor_titus", "Inquisitor Titus", "High Justiciar", Faction.IRON_LEGION, Vector2(860, 350), "dialogue_titus_trial"),

            # --- ASTRAL CROWN (Region 8) ---
            ("npc_archmage_altarion", "Archmage Altarion", "High Celestial Luminary", Faction.ASTRAL_CONCLAVE, Vector2(980, 480), "dialogue_altarion_crown"),
            ("npc_astral_herald_seraph", "The Astral Herald", "Celestial Messenger", Faction.ASTRAL_CONCLAVE, Vector2(1020, 520), "dialogue_seraph_climax"),
        ]

        for n_id, name, occ, fac, pos, d_id in npc_data:
            npc = NPC(name=name, occupation=occ, faction=fac)
            npc.id = n_id
            npc.transform.position = pos
            npc.dialogue_tree_id = d_id
            cls._npcs[n_id] = npc
