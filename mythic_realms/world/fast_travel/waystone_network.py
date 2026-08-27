"""
Mythic Realms - Fast Travel Waystone Network
============================================
Ancient teleportation obelisks, discovery flags, and region transit routes.
"""

from dataclasses import dataclass
from typing import Dict, List, Optional

from mythic_realms.math_2d.vector2 import Vector2


@dataclass
class WaystoneNode:
    id: str
    name: str
    region_id: str
    world_position: Vector2
    is_unlocked: bool = False


class WaystoneNetwork:
    def __init__(self):
        self._waystones: Dict[str, WaystoneNode] = {}
        self._initialize_network()

    def _initialize_network(self) -> None:
        nodes = [
            WaystoneNode("ws_oakhaven", "Oakhaven Town Square", "oakhaven_vale", Vector2(400, 380), is_unlocked=True),
            WaystoneNode("ws_whispering_grove", "Whispering Grove Obelisk", "whispering_woods", Vector2(750, 420)),
            WaystoneNode("ws_sunken_mire", "Sunken Temple Waystone", "sunken_mire", Vector2(500, 600)),
            WaystoneNode("ws_frostpeak", "Frostpeak Mountain Shelter", "frostpeak_crags", Vector2(600, 300)),
            WaystoneNode("ws_cinderfall", "Cinderfall Oasis Monolith", "cinderfall_dunes", Vector2(800, 700)),
            WaystoneNode("ws_underdeep", "Underdeep Cavern Gate", "underdeep_caverns", Vector2(450, 550)),
            WaystoneNode("ws_ironhold", "Ironhold Citadel Bastion", "ironhold_citadel", Vector2(900, 400)),
            WaystoneNode("ws_astral_crown", "Sanctum of the Astral Crown", "astral_crown", Vector2(1000, 500)),
        ]
        for node in nodes:
            self._waystones[node.id] = node

    def unlock_waystone(self, waystone_id: str) -> bool:
        if waystone_id in self._waystones:
            node = self._waystones[waystone_id]
            if not node.is_unlocked:
                node.is_unlocked = True
                return True
        return False

    def get_unlocked_waystones(self) -> List[WaystoneNode]:
        return [ws for ws in self._waystones.values() if ws.is_unlocked]

    def get_waystone(self, waystone_id: str) -> Optional[WaystoneNode]:
        return self._waystones.get(waystone_id)
