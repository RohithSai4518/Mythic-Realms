"""
Mythic Realms - Comprehensive Open-World Region Catalogue
=========================================================
8 Explorable World Regions with unique biome hazards, weather, and ambient properties:
1. Oakhaven Vale (Lush temperate starting meadows)
2. Whispering Woods (Dense enchanted twilight canopy)
3. Sunken Mire (Noxious swamp with toxic bogs)
4. Frostpeak Crags (Glacial mountains with freezing blizzards)
5. Cinderfall Dunes (Scorching desert ruins)
6. Underdeep Caverns (Subterranean bioluminescent abyss)
7. Ironhold Citadel (Fortified military stronghold)
8. Astral Crown (Floating celestial sanctuary)
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Dict, List, Optional

from mythic_realms.world.environment import BiomeType, WeatherType
from mythic_realms.world.region import Region


class RegionHazard(str, Enum):
    NONE = "NONE"
    POISON_MIASMA = "POISON_MIASMA"
    FREEZING_COLD = "FREEZING_COLD"
    DESERT_HEAT = "DESERT_HEAT"
    COSMIC_RADIATION = "COSMIC_RADIATION"


@dataclass
class RegionDefinition:
    id: str
    name: str
    description: str
    biome: BiomeType
    recommended_level: int
    hazard: RegionHazard = RegionHazard.NONE
    ambient_color_hex: str = "#FFFFFF"
    weather_pool: List[WeatherType] = field(default_factory=lambda: [WeatherType.CLEAR])
    monsters_pool: List[str] = field(default_factory=list)


class RegionCatalogue:
    _regions: Dict[str, RegionDefinition] = {}

    @classmethod
    def get_region(cls, region_id: str) -> Optional[RegionDefinition]:
        if not cls._regions:
            cls._init_regions()
        return cls._regions.get(region_id)

    @classmethod
    def get_all_regions(cls) -> List[RegionDefinition]:
        if not cls._regions:
            cls._init_regions()
        return list(cls._regions.values())

    @classmethod
    def _init_regions(cls) -> None:
        defs = [
            RegionDefinition("oakhaven_vale", "Oakhaven Vale", "Serene fertile plains and rolling green hills.", BiomeType.PLAINS, 1, RegionHazard.NONE, "#E8F5E9", [WeatherType.CLEAR, WeatherType.RAIN], ["goblin_scout", "wild_boar"]),
            RegionDefinition("whispering_woods", "Whispering Woods", "Enchanted forest bathed in eternal twilight.", BiomeType.FOREST, 4, RegionHazard.NONE, "#C8E6C9", [WeatherType.FOG, WeatherType.CLEAR], ["forest_spider", "corrupted_treant"]),
            RegionDefinition("sunken_mire", "Sunken Mire", "Murky wetlands filled with venomous bogs and ruins.", BiomeType.SWAMP, 8, RegionHazard.POISON_MIASMA, "#DCEDC8", [WeatherType.RAIN, WeatherType.FOG], ["bog_lurker", "swamp_hag"]),
            RegionDefinition("frostpeak_crags", "Frostpeak Crags", "Towering mountain summits battered by blizzards.", BiomeType.SNOW, 12, RegionHazard.FREEZING_COLD, "#E1F5FE", [WeatherType.SNOW, WeatherType.STORM], ["frost_wolf", "ice_golem"]),
            RegionDefinition("cinderfall_dunes", "Cinderfall Dunes", "Endless shifting sand dunes and buried pyramids.", BiomeType.DESERT, 18, RegionHazard.DESERT_HEAT, "#FFF3E0", [WeatherType.CLEAR], ["sand_stalker", "cinder_mummy"]),
            RegionDefinition("underdeep_caverns", "Underdeep Caverns", "Subterranean fungal caverns and forgotten mines.", BiomeType.DUNGEON, 26, RegionHazard.NONE, "#EDE7F6", [WeatherType.CLEAR], ["shadow_stalker", "cavern_troll"]),
            RegionDefinition("ironhold_citadel", "Ironhold Citadel", "Impenetrable volcanic fortress of the Iron Legion.", BiomeType.VOLCANIC, 35, RegionHazard.NONE, "#FFEBEE", [WeatherType.STORM, WeatherType.CLEAR], ["iron_legionnaire", "dread_knight"]),
            RegionDefinition("astral_crown", "Sanctum of the Astral Crown", "Floating celestial islands bathed in cosmic light.", BiomeType.COASTAL, 45, RegionHazard.COSMIC_RADIATION, "#E0F7FA", [WeatherType.CLEAR], ["astral_construct"]),
        ]
        for r in defs:
            cls._regions[r.id] = r
