"""
Mythic Realms - Master World Simulation Manager
================================================
Coordinates active region tilemap, environmental clock, interactables,
spawn tables, and seamless region transitions.
"""

from typing import Dict, List, Optional

from mythic_realms.core.events import EventBus, RegionEnteredEvent
from mythic_realms.core.logger import LogChannel, log_info
from mythic_realms.entities.entity_manager import EntityManager
from mythic_realms.math_2d.vector2 import Vector2
from mythic_realms.world.environment import WorldEnvironment
from mythic_realms.world.interactables import Interactable
from mythic_realms.world.map_generator import MapGenerator
from mythic_realms.world.region import Region, RegionCatalogue
from mythic_realms.world.tile import TileType
from mythic_realms.world.tilemap import Tilemap


class World:
    """Master open-world container managing active tilemap, atmosphere, and interactables."""
    def __init__(self, entity_manager: EntityManager):
        self.entity_manager = entity_manager
        self.environment = WorldEnvironment()
        self.current_region_id: str = "oakhaven_vale"
        self.active_region: Region = RegionCatalogue.get_region("oakhaven_vale") # type: ignore
        self.tilemap: Tilemap = Tilemap(width=50, height=50)
        self.interactables: List[Interactable] = []
        self.event_bus = EventBus.get_instance()

    def initialize(self) -> None:
        """Load starting region."""
        self.load_region("oakhaven_vale")

    def load_region(self, region_id: str, spawn_pos: Optional[Vector2] = None) -> None:
        """Transition into a new world region."""
        old_id = self.current_region_id
        region = RegionCatalogue.get_region(region_id)
        if not region:
            return

        log_info(LogChannel.WORLD, f"Loading region: {region.name} (Danger Lv: {region.danger_level})")
        self.current_region_id = region_id
        self.active_region = region

        # Generate / Load Tilemap for region
        if region_id == "oakhaven_vale":
            self.tilemap = MapGenerator.generate_wilderness(50, 50, TileType.GRASS, TileType.TREE_TRUNK, density=0.08, seed=101)
        elif region_id == "whispering_woods":
            self.tilemap = MapGenerator.generate_wilderness(60, 60, TileType.SWAMP_MUD, TileType.TREE_TRUNK, density=0.18, seed=202)
        elif region_id == "underdeep_caverns":
            self.tilemap = MapGenerator.generate_dungeon_bsp(60, 60, seed=303)
        elif region_id == "ironhold_citadel":
            self.tilemap = MapGenerator.generate_dungeon_bsp(65, 65, seed=404)
        else:
            self.tilemap = MapGenerator.generate_wilderness(50, 50, TileType.SAND, TileType.WALL_STONE, density=0.10, seed=505)

        # Clear old region interactables
        for item in self.interactables:
            self.entity_manager.remove_entity(item.id)
        self.interactables.clear()

        # Spawn default region chests / shrines
        chest = Interactable(
            name=f"{region.name} Supply Cache",
            gold_contents=25 + region.danger_level * 5
        )
        chest.transform.position = Vector2(250, 250)
        self.interactables.append(chest)
        self.entity_manager.spawn(chest)

        self.event_bus.dispatch(
            RegionEnteredEvent(
                region_id=region_id,
                previous_region_id=old_id
            )
        )

    def update(self, dt: float) -> None:
        self.environment.update(dt)

        # Check region portal triggers
        player_list = self.entity_manager.get_by_tag("player")
        if player_list:
            player = player_list[0]
            for portal in self.active_region.portals:
                if portal.trigger_bounds.contains_point(player.transform.position):
                    self.load_region(portal.target_region_id, portal.target_spawn_pos)
                    player.transform.position = portal.target_spawn_pos
                    break
