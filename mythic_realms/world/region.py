"""
Mythic Realms - Open-World Region Definitions
=============================================
Defines the 8 regions of Aethelgard with environmental properties,
danger ratings, spawn coordinates, music themes, and connection portals.
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional

from mythic_realms.math_2d.rect import Rect
from mythic_realms.math_2d.vector2 import Vector2


@dataclass
class RegionPortal:
    id: str
    target_region_id: str
    target_spawn_pos: Vector2
    trigger_bounds: Rect
    prompt_text: str = "Press E to travel"


@dataclass
class Region:
    id: str
    name: str
    description: str
    danger_level: int  # 1 to 50
    default_spawn: Vector2
    map_width: int = 80
    map_height: int = 80
    ambient_color: str = "#FFFFFF"
    bgm_track_id: str = "oakhaven_theme"
    portals: List[RegionPortal] = field(default_factory=list)


class RegionCatalogue:
    """Master registry of all 8 explorable regions in Aethelgard."""
    _regions: Dict[str, Region] = {}

    @classmethod
    def get_all_regions(cls) -> Dict[str, Region]:
        if not cls._regions:
            cls._init_regions()
        return cls._regions

    @classmethod
    def get_region(cls, region_id: str) -> Optional[Region]:
        if not cls._regions:
            cls._init_regions()
        return cls._regions.get(region_id)

    @classmethod
    def _init_regions(cls) -> None:
        cls._regions = {
            "oakhaven_vale": Region(
                id="oakhaven_vale",
                name="Oakhaven Vale",
                description="Peaceful starting farmland surrounded by ancient oaks, bustling with novice merchants and villagers.",
                danger_level=1,
                default_spawn=Vector2(400, 400),
                ambient_color="#FFF8E7",
                bgm_track_id="vale_serenade",
                portals=[
                    RegionPortal(
                        id="portal_to_woods",
                        target_region_id="whispering_woods",
                        target_spawn_pos=Vector2(100, 400),
                        trigger_bounds=Rect(1200, 350, 64, 100),
                        prompt_text="Enter Whispering Woods"
                    )
                ]
            ),
            "whispering_woods": Region(
                id="whispering_woods",
                name="Whispering Woods",
                description="Dense primordial canopy plagued by corrupted predators, shadowed clearings, and lost ruins.",
                danger_level=5,
                default_spawn=Vector2(120, 400),
                ambient_color="#E8F5E9",
                bgm_track_id="forest_whispers",
                portals=[
                    RegionPortal(
                        id="portal_to_vale",
                        target_region_id="oakhaven_vale",
                        target_spawn_pos=Vector2(1150, 400),
                        trigger_bounds=Rect(40, 350, 64, 100),
                        prompt_text="Return to Oakhaven Vale"
                    ),
                    RegionPortal(
                        id="portal_to_mire",
                        target_region_id="sunken_mire",
                        target_spawn_pos=Vector2(100, 400),
                        trigger_bounds=Rect(1200, 350, 64, 100),
                        prompt_text="Venture into Sunken Mire"
                    )
                ]
            ),
            "sunken_mire": Region(
                id="sunken_mire",
                name="Sunken Mire",
                description="Fetid swamplands teeming with poison miasma, submerged stone altars, and deep bog lurkers.",
                danger_level=12,
                default_spawn=Vector2(120, 400),
                ambient_color="#E0F2F1",
                bgm_track_id="mire_requiem"
            ),
            "frostpeak_crags": Region(
                id="frostpeak_crags",
                name="Frostpeak Crags",
                description="Treacherous glacial mountain paths battered by howling blizzards and defended by frost elementals.",
                danger_level=20,
                default_spawn=Vector2(120, 400),
                ambient_color="#E1F5FE",
                bgm_track_id="frost_summit"
            ),
            "cinderfall_dunes": Region(
                id="cinderfall_dunes",
                name="Cinderfall Dunes",
                description="Scorching desert expanse concealing sun-bleached monuments, sand burrowers, and nomad traders.",
                danger_level=28,
                default_spawn=Vector2(120, 400),
                ambient_color="#FFF9C4",
                bgm_track_id="dune_mirage"
            ),
            "underdeep_caverns": Region(
                id="underdeep_caverns",
                name="Underdeep Caverns",
                description="Subterranean abyss of glowing crystal veins, rich mineral deposits, and lurking horrors.",
                danger_level=35,
                default_spawn=Vector2(120, 400),
                ambient_color="#ECEFF1",
                bgm_track_id="abyssal_echoes"
            ),
            "ironhold_citadel": Region(
                id="ironhold_citadel",
                name="Ironhold Citadel",
                description="Impenetrable fortress of heavy iron gates, mechanical war engines, and disciplined legionnaires.",
                danger_level=42,
                default_spawn=Vector2(120, 400),
                ambient_color="#CFD8DC",
                bgm_track_id="iron_march"
            ),
            "astral_crown": Region(
                id="astral_crown",
                name="Sanctum of the Astral Crown",
                description="Celestial realm of shattered gravity, ethereal energy rifts, and the cosmic throne of the Void Sovereign.",
                danger_level=50,
                default_spawn=Vector2(400, 600),
                ambient_color="#EDE7F6",
                bgm_track_id="astral_climax"
            ),
        }
