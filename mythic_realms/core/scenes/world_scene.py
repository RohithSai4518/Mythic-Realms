"""
Mythic Realms - Core Scene Implementations
==========================================
Concrete scenes for Overworld exploration, Dungeon crawling, and Menus.
"""

from typing import Any, Dict, Optional

from mythic_realms.core.scenes.scene import Scene, SceneState


class WorldScene(Scene):
    """Active open-world exploration scene."""
    def __init__(self, scene_id: str = "scene_world"):
        super().__init__(scene_id, "Overworld Realm")
        self.region_id: str = "oakhaven_vale"
        self.world_manager: Optional[Any] = None
        self.player_ref: Optional[Any] = None

    def on_enter(self, **kwargs: Any) -> None:
        super().on_enter(**kwargs)
        self.region_id = kwargs.get("region_id", "oakhaven_vale")
        self.world_manager = kwargs.get("world_manager")
        self.player_ref = kwargs.get("player")

    def update(self, dt: float) -> None:
        super().update(dt)
        if self.world_manager and hasattr(self.world_manager, "update"):
            self.world_manager.update(dt)

    def render(self, renderer: Any) -> None:
        if self.world_manager and hasattr(self.world_manager, "render"):
            self.world_manager.render(renderer)


class DungeonScene(Scene):
    """Subterranean dungeon & boss chamber scene."""
    def __init__(self, scene_id: str = "scene_dungeon"):
        super().__init__(scene_id, "Dungeon Chamber")
        self.dungeon_id: str = "catacombs"
        self.floor_level: int = 1
        self.is_boss_room: bool = False

    def on_enter(self, **kwargs: Any) -> None:
        super().on_enter(**kwargs)
        self.dungeon_id = kwargs.get("dungeon_id", "catacombs")
        self.floor_level = kwargs.get("floor", 1)
        self.is_boss_room = kwargs.get("is_boss", False)

    def update(self, dt: float) -> None:
        super().update(dt)

    def render(self, renderer: Any) -> None:
        pass


class MenuScene(Scene):
    """Interactive Title & Main Menu scene."""
    def __init__(self, scene_id: str = "scene_menu"):
        super().__init__(scene_id, "Main Title Menu")
        self.selected_index: int = 0
        self.menu_options = ["Continue", "New Adventure", "Load Game", "Options", "Quit"]

    def update(self, dt: float) -> None:
        super().update(dt)

    def render(self, renderer: Any) -> None:
        pass

    def handle_input(self, action: str, data: Any = None) -> bool:
        if action == "NAV_DOWN":
            self.selected_index = (self.selected_index + 1) % len(self.menu_options)
            return True
        elif action == "NAV_UP":
            self.selected_index = (self.selected_index - 1) % len(self.menu_options)
            return True
        return False
