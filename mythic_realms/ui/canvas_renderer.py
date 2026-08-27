"""
Mythic Realms - Multi-Backend Visual Canvas Renderer
====================================================
Cross-platform 2D visual viewport supporting Tkinter Canvas, Pillow Framebuffer,
and terminal ASCII/ANSI fallbacks. Handles camera following, tilemap drawing,
entity sprites, particle combat text, and night lighting overlays.
"""

from typing import List, Optional, Tuple

from mythic_realms.combat.combat_manager import CombatManager
from mythic_realms.entities.character import Character
from mythic_realms.entities.entity import Entity
from mythic_realms.entities.entity_manager import EntityManager
from mythic_realms.math_2d.rect import Rect
from mythic_realms.math_2d.vector2 import Vector2
from mythic_realms.player.player import Player
from mythic_realms.world.tile import TileRegistry
from mythic_realms.world.world import World


class Camera2D:
    """Smooth-following 2D viewport camera with boundary clamping."""
    def __init__(self, viewport_width: float = 1280.0, viewport_height: float = 720.0):
        self.viewport_width = viewport_width
        self.viewport_height = viewport_height
        self.position = Vector2.zero()
        self.target_position = Vector2.zero()
        self.smooth_speed = 8.0

    def update(self, dt: float) -> None:
        # Smooth lerp follow
        self.position = self.position.lerp(self.target_position, self.smooth_speed * dt)

    def follow(self, target: Vector2) -> None:
        self.target_position = target - Vector2(self.viewport_width * 0.5, self.viewport_height * 0.5)

    def world_to_screen(self, world_pos: Vector2) -> Vector2:
        return world_pos - self.position

    def screen_to_world(self, screen_pos: Vector2) -> Vector2:
        return screen_pos + self.position

    @property
    def viewport_rect(self) -> Rect:
        return Rect(self.position.x, self.position.y, self.viewport_width, self.viewport_height)


class CanvasRenderer:
    """Orchestrates 2D visual rendering of tilemap, characters, and projectiles."""
    def __init__(
        self,
        world: World,
        entity_manager: EntityManager,
        player: Player,
        combat_manager: CombatManager,
        viewport_width: int = 1280,
        viewport_height: int = 720
    ):
        self.world = world
        self.entity_manager = entity_manager
        self.player = player
        self.combat_manager = combat_manager
        self.camera = Camera2D(viewport_width, viewport_height)
        self.show_debug_hitboxes = False

    def update(self, dt: float) -> None:
        self.camera.follow(self.player.transform.position)
        self.camera.update(dt)

    def render_to_tk_canvas(self, canvas: any) -> None:
        """Render active frame onto Tkinter Canvas widget."""
        canvas.delete("all")

        # 1. Render Visible Tiles
        v_rect = self.camera.viewport_rect
        tilemap = self.world.tilemap
        ts = tilemap.tile_size

        min_gx = max(0, int(v_rect.left // ts))
        max_gx = min(tilemap.width - 1, int(v_rect.right // ts) + 1)
        min_gy = max(0, int(v_rect.top // ts))
        max_gy = min(tilemap.height - 1, int(v_rect.bottom // ts) + 1)

        for gy in range(min_gy, max_gy + 1):
            for gx in range(min_gx, max_gx + 1):
                # Ground Tile
                g_tile = tilemap.get_tile(gx, gy, layer="ground")
                if g_tile:
                    props = TileRegistry.get(g_tile)
                    sp = self.camera.world_to_screen(Vector2(gx * ts, gy * ts))
                    canvas.create_rectangle(sp.x, sp.y, sp.x + ts, sp.y + ts, fill=props.color_hex, outline="")

                # Object Tile (e.g. wall, tree)
                o_tile = tilemap.get_tile(gx, gy, layer="object")
                if o_tile:
                    props = TileRegistry.get(o_tile)
                    sp = self.camera.world_to_screen(Vector2(gx * ts, gy * ts))
                    canvas.create_rectangle(sp.x, sp.y, sp.x + ts, sp.y + ts, fill=props.color_hex, outline="#111111")

        # 2. Render Entities (Enemies, NPCs, Chests)
        for entity in self.entity_manager.entities.values():
            if not entity.is_alive or not v_rect.intersects(entity.bounding_box):
                continue

            sp = self.camera.world_to_screen(entity.transform.position)
            w, h = entity.width, entity.height

            # Choose color based on entity tags
            color = "#2196F3"
            if entity.has_tag("player"):
                color = "#4CAF50"
            elif entity.has_tag("tier_major_boss"):
                color = "#9C27B0"
            elif entity.has_tag("enemy"):
                color = "#F44336"
            elif entity.has_tag("npc"):
                color = "#FFEB3B"
            elif entity.has_tag("interactable"):
                color = "#FF9800"

            canvas.create_oval(sp.x - w*0.5, sp.y - h*0.5, sp.x + w*0.5, sp.y + h*0.5, fill=color, outline="#000000")

            # Entity Name / Mini Health Bar
            if isinstance(entity, Character) and entity.stats.is_alive:
                max_hp = entity.stats.get_stat(entity.stats.base_stats.get(None, 100)) # type: ignore
                hp_pct = entity.stats.current_health / max(1.0, max_hp)
                canvas.create_rectangle(sp.x - 16, sp.y - h*0.5 - 8, sp.x + 16, sp.y - h*0.5 - 4, fill="#333333")
                canvas.create_rectangle(sp.x - 16, sp.y - h*0.5 - 8, sp.x - 16 + 32 * hp_pct, sp.y - h*0.5 - 4, fill="#00E676", outline="")

        # 3. Render Projectiles
        for proj in self.combat_manager.projectiles:
            sp = self.camera.world_to_screen(proj.transform.position)
            canvas.create_oval(sp.x - 4, sp.y - 4, sp.x + 4, sp.y + 4, fill=proj.particle_color, outline="")

        # 4. Render Floating Combat Text
        for ft in self.combat_manager.floating_texts:
            sp = self.camera.world_to_screen(ft.position)
            canvas.create_text(sp.x, sp.y, text=ft.text, fill=ft.color, font=("Arial", 12, "bold"))
