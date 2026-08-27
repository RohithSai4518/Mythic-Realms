"""
Mythic Realms - Master Playable Game Application
================================================
Interactive 2D visual open-world RPG game launcher supporting 60 FPS real-time
rendering, WASD movement, melee & spell casting, NPC dialogue, inventory,
crafting, quest journal, and save/load system.
"""

import os
import sys
import time
import tkinter as tk
from typing import Optional

from mythic_realms.combat.combat_manager import CombatManager
from mythic_realms.core.config import GameConfig
from mythic_realms.core.engine import GameEngine
from mythic_realms.core.events import EventBus
from mythic_realms.core.logger import LogChannel, log_info
from mythic_realms.crafting.crafting_manager import CraftingManager
from mythic_realms.crafting.crafting_station import CraftingStationType
from mythic_realms.dialogue.dialogue_manager import DialogueManager
from mythic_realms.economy.currency import Wallet
from mythic_realms.economy.economy_manager import EconomyManager
from mythic_realms.enemies.boss_encounters import BossEncounters
from mythic_realms.enemies.enemy_types import EnemyFactory
from mythic_realms.enemies.spawn_tables import RegionalSpawnRegistry
from mythic_realms.entities.entity_manager import EntityManager
from mythic_realms.inventory.container import InventoryContainer
from mythic_realms.inventory.equipment_slots import EquipmentLoadout
from mythic_realms.inventory.item_database import ItemDatabase
from mythic_realms.npcs.npc_registry import NPCRegistry
from mythic_realms.npcs.reputation import ReputationManager
from mythic_realms.player.controller import InputAction
from mythic_realms.player.player import Player
from mythic_realms.quests.quest_log import QuestLog
from mythic_realms.quests.quest_tracker import QuestTracker
from mythic_realms.save_system.save_manager import SaveManager
from mythic_realms.ui.canvas_renderer import CanvasRenderer
from mythic_realms.ui.hud import GameHUD
from mythic_realms.ui.menu_system import MenuManager, MenuState
from mythic_realms.world.world import World


class MythicRealmsApp:
    """Primary graphical window and input loop coordinator."""
    def __init__(self, config: Optional[GameConfig] = None):
        self.config = config or GameConfig.load()
        self.engine = GameEngine(self.config)

        # 1. Initialize Subsystems
        self.entity_manager = EntityManager()
        self.world = World(self.entity_manager)
        self.combat_manager = CombatManager(self.entity_manager)
        self.dialogue_manager = DialogueManager()

        # 2. Player & Systems
        self.player = Player("Aethelgard Hero")
        self.entity_manager.spawn(self.player)

        self.inventory = InventoryContainer(capacity=30)
        self.equipment = EquipmentLoadout(self.player.stats)
        self.wallet = Wallet(gold=120)
        self.reputation = ReputationManager()
        self.economy = EconomyManager(self.wallet, self.inventory, self.reputation)
        self.crafting = CraftingManager(self.inventory)
        self.quest_log = QuestLog()
        self.quest_tracker = QuestTracker(self.quest_log)
        self.save_manager = SaveManager(self.config.gameplay.save_directory)
        self.menu_manager = MenuManager()

        # 3. Renderer & UI
        self.renderer = CanvasRenderer(
            self.world, self.entity_manager, self.player, self.combat_manager,
            self.config.display.window_width, self.config.display.window_height
        )
        self.hud = GameHUD(self.player, self.quest_log, self.world, self.combat_manager)

        # Seed starter items and quests
        self._seed_starter_content()

        # GUI Window
        self.root: Optional[tk.Tk] = None
        self.canvas: Optional[tk.Canvas] = None
        self.is_running = False
        self.last_tick_time = time.perf_counter()

    def _seed_starter_content(self) -> None:
        """Equip hero with starter blade and accept introductory quest."""
        starter_sword = ItemDatabase.get_item("rusty_sword")
        if starter_sword:
            self.equipment.equip(starter_sword) # type: ignore

        starter_potion = ItemDatabase.get_item("minor_healing_potion")
        if starter_potion:
            self.inventory.add_item(starter_potion, 3)

        self.quest_log.start_quest("main_01_gathering_storm")

        # Spawn regional NPCs in world
        for npc in NPCRegistry.get_all_npcs():
            self.entity_manager.spawn(npc)

        # Spawn initial enemies
        for i in range(4):
            goblin = EnemyFactory.create_goblin_skirmisher(self.combat_manager)
            from mythic_realms.math_2d.vector2 import Vector2
            goblin.transform.position = Vector2(300 + i * 80, 500 + (i % 2) * 50)
            self.entity_manager.spawn(goblin)

    def setup_window(self) -> None:
        """Create Tkinter GUI Window and bind input listeners."""
        self.root = tk.Tk()
        self.root.title(f"{self.config.display.title} v{self.config.display.version}")
        self.root.geometry(f"{self.config.display.window_width}x{self.config.display.window_height}")
        self.root.configure(bg="#111111")
        self.root.resizable(False, False)

        self.canvas = tk.Canvas(
            self.root,
            width=self.config.display.window_width,
            height=self.config.display.window_height,
            bg="#111111",
            highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)

        # Bind Keyboard Events
        self.root.bind("<KeyPress>", self._on_key_press)
        self.root.bind("<KeyRelease>", self._on_key_release)
        self.root.bind("<Button-1>", self._on_mouse_click)
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    def _on_key_press(self, event: tk.Event) -> None:
        key = event.keysym.lower()

        # Movement
        if key in ("w", "up"):
            self.player.controller.press_action(InputAction.MOVE_UP)
        elif key in ("s", "down"):
            self.player.controller.press_action(InputAction.MOVE_DOWN)
        elif key in ("a", "left"):
            self.player.controller.press_action(InputAction.MOVE_LEFT)
        elif key in ("d", "right"):
            self.player.controller.press_action(InputAction.MOVE_RIGHT)
        elif key in ("shift_l", "shift_r"):
            self.player.controller.press_action(InputAction.SPRINT)
        elif key == "space":
            self.player.controller.press_action(InputAction.DODGE_ROLL)

        # Primary Attack (F or J)
        elif key in ("f", "j"):
            self.combat_manager.trigger_attack(self.player, "slash")

        # Abilities (1, 2, 3, 4)
        elif key == "1":
            self.combat_manager.trigger_attack(self.player, "flame_burst")
        elif key == "2":
            self.combat_manager.trigger_attack(self.player, "whirlwind_cleave")
        elif key == "3":
            self.combat_manager.trigger_attack(self.player, "shadow_step")
        elif key == "4":
            self.combat_manager.trigger_attack(self.player, "frost_nova")

        # Interaction (E)
        elif key == "e":
            self._handle_interaction()

        # Menus (I: Inventory, Q: Quests, K: Skills, Escape: Pause)
        elif key == "i":
            self.menu_manager.toggle_menu(MenuState.INVENTORY)
        elif key == "q":
            self.menu_manager.toggle_menu(MenuState.QUEST_JOURNAL)
        elif key == "k":
            self.menu_manager.toggle_menu(MenuState.SKILL_TREE)
        elif key == "escape":
            self.menu_manager.toggle_menu(MenuState.PAUSE_MENU)

    def _on_key_release(self, event: tk.Event) -> None:
        key = event.keysym.lower()
        if key in ("w", "up"):
            self.player.controller.release_action(InputAction.MOVE_UP)
        elif key in ("s", "down"):
            self.player.controller.release_action(InputAction.MOVE_DOWN)
        elif key in ("a", "left"):
            self.player.controller.release_action(InputAction.MOVE_LEFT)
        elif key in ("d", "right"):
            self.player.controller.release_action(InputAction.MOVE_RIGHT)
        elif key in ("shift_l", "shift_r"):
            self.player.controller.release_action(InputAction.SPRINT)
        elif key == "space":
            self.player.controller.release_action(InputAction.DODGE_ROLL)

    def _on_mouse_click(self, event: tk.Event) -> None:
        # Screen to World Target Attack
        from mythic_realms.math_2d.vector2 import Vector2
        screen_pos = Vector2(event.x, event.y)
        world_target = self.renderer.camera.screen_to_world(screen_pos)
        self.combat_manager.trigger_attack(self.player, "slash", target_pos=world_target)

    def _handle_interaction(self) -> None:
        """Check nearby NPCs or interactables."""
        # 1. Check NPCs
        for npc in self.entity_manager.get_by_tag("npc"):
            if isinstance(npc, NPC) and npc.can_talk_to(self.player):
                if npc.dialogue_tree_id:
                    self.dialogue_manager.start_dialogue(npc.dialogue_tree_id, self)
                    self.quest_tracker.talk_to_npc(npc.id)
                    return

        # 2. Check Interactables
        for obj in self.world.interactables:
            if obj.can_interact(self.player):
                msg = obj.interact(self.player)
                log_info(LogChannel.WORLD, msg)
                return

    def run(self) -> None:
        """Start the interactive game window and render loop."""
        self.setup_window()
        self.world.initialize()
        self.is_running = True
        self.last_tick_time = time.perf_counter()
        self._game_tick()
        if self.root:
            self.root.mainloop()

    def _game_tick(self) -> None:
        if not self.is_running:
            return

        current_time = time.perf_counter()
        dt = min(0.05, current_time - self.last_tick_time)
        self.last_tick_time = current_time

        # Update Simulation (if not in modal menu)
        if not self.menu_manager.is_menu_open and not self.dialogue_manager.is_in_dialogue:
            self.player.update(dt)
            self.entity_manager.update(dt)
            self.combat_manager.update(dt)
            self.world.update(dt)
            self.renderer.update(dt)

        # Render Frame
        if self.canvas:
            self.renderer.render_to_tk_canvas(self.canvas)
            self._render_hud_overlay()

        # Schedule Next Tick (~60 FPS)
        if self.root:
            self.root.after(16, self._game_tick)

    def _render_hud_overlay(self) -> None:
        """Draw HUD gauges, status text, and hotbar on canvas."""
        if not self.canvas:
            return
        state = self.hud.get_hud_state()

        # 1. Health Bar (Red)
        self.canvas.create_rectangle(20, 20, 220, 36, fill="#222222", outline="#444444")
        self.canvas.create_rectangle(20, 20, 20 + 200 * state["health"]["ratio"], 36, fill="#E53935", outline="")
        self.canvas.create_text(120, 28, text=f"HP: {int(state['health']['current'])} / {int(state['health']['max'])}", fill="#FFFFFF", font=("Arial", 9, "bold"))

        # 2. Stamina Bar (Green)
        self.canvas.create_rectangle(20, 42, 220, 54, fill="#222222", outline="#444444")
        self.canvas.create_rectangle(20, 42, 20 + 200 * state["stamina"]["ratio"], 54, fill="#43A047", outline="")

        # 3. Mana Bar (Blue)
        self.canvas.create_rectangle(20, 58, 220, 70, fill="#222222", outline="#444444")
        self.canvas.create_rectangle(20, 58, 20 + 200 * state["mana"]["ratio"], 70, fill="#1E88E5", outline="")

        # 4. Level & Region Badge
        self.canvas.create_text(20, 90, text=f"Level {state['level']}  |  {state['region_name']}  |  {state['time_str']}", anchor="w", fill="#FFD700", font=("Arial", 11, "bold"))

        # 5. Tracked Quest
        tq = state.get("tracked_quest")
        if tq:
            self.canvas.create_text(self.config.display.window_width - 20, 20, text=f"[QUEST] {tq['title']}", anchor="ne", fill="#FFD700", font=("Arial", 11, "bold"))
            for i, obj in enumerate(tq["objectives"]):
                status_icon = "✓" if obj["done"] else "○"
                self.canvas.create_text(
                    self.config.display.window_width - 20, 40 + i * 18,
                    text=f"{status_icon} {obj['desc']} ({obj['cur']}/{obj['tgt']})",
                    anchor="ne", fill="#FFFFFF", font=("Arial", 10)
                )

        # 6. Controls Help Hint
        self.canvas.create_text(
            20, self.config.display.window_height - 20,
            text="WASD: Move | Shift: Sprint | Space: Roll | J/F: Attack | 1-4: Spells | E: Interact | I: Inventory | Q: Quest Log | K: Skills",
            anchor="w", fill="#AAAAAA", font=("Arial", 9)
        )

    def on_close(self) -> None:
        self.is_running = False
        if self.root:
            self.root.destroy()


def main() -> None:
    app = MythicRealmsApp()
    app.run()


if __name__ == "__main__":
    main()
