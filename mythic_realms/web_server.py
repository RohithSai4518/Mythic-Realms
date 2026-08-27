"""
Mythic Realms - Enhanced Web Canvas RPG Experience
===================================================
A polished, beginner-friendly web client with intuitive UI, visual avatars,
onscreen action buttons, sound effects, minimap radar, and step-by-step guidance.
"""

from http.server import HTTPServer, SimpleHTTPRequestHandler
import json
import os
from pathlib import Path
from socketserver import ThreadingMixIn
import threading
import time
from typing import Optional

from mythic_realms.combat.combat_manager import CombatManager
from mythic_realms.core.config import GameConfig
from mythic_realms.crafting.crafting_manager import CraftingManager
from mythic_realms.dialogue.dialogue_manager import DialogueManager
from mythic_realms.economy.currency import Wallet
from mythic_realms.economy.economy_manager import EconomyManager
from mythic_realms.enemies.enemy_types import EnemyFactory
from mythic_realms.entities.character import Character, Direction
from mythic_realms.entities.entity_manager import EntityManager
from mythic_realms.entities.stats import StatType
from mythic_realms.inventory.consumable import Consumable
from mythic_realms.inventory.container import InventoryContainer
from mythic_realms.inventory.equipment import EquipSlot, Equipment
from mythic_realms.inventory.equipment_slots import EquipmentLoadout
from mythic_realms.inventory.item_database import ItemDatabase
from mythic_realms.math_2d.vector2 import Vector2
from mythic_realms.npcs.npc_registry import NPCRegistry
from mythic_realms.npcs.reputation import ReputationManager
from mythic_realms.player.controller import InputAction
from mythic_realms.player.player import Player
from mythic_realms.quests.quest_log import QuestLog
from mythic_realms.quests.quest_tracker import QuestTracker
from mythic_realms.save_system.save_manager import SaveManager
from mythic_realms.ui.canvas_renderer import Camera2D
from mythic_realms.ui.hud import GameHUD
from mythic_realms.world.tile import TileRegistry
from mythic_realms.world.world import World


class ThreadedHTTPServer(ThreadingMixIn, HTTPServer):
    daemon_threads = True


class WebGameInstance:
    """Synchronized game world instance for web client."""
    def __init__(self):
        self.lock = threading.Lock()
        self.config = GameConfig()
        self.entity_manager = EntityManager()
        self.world = World(self.entity_manager)
        self.world.initialize()

        self.combat_manager = CombatManager(self.entity_manager)
        self.dialogue_manager = DialogueManager()

        # Initialize Player
        self.player = Player("Hero of Aethelgard")
        self.player.transform.position = Vector2(400, 400)
        self.entity_manager.spawn(self.player)

        self.inventory = InventoryContainer(capacity=30)
        self.equipment = EquipmentLoadout(self.player.stats)
        self.wallet = Wallet(gold=250)
        self.reputation = ReputationManager()
        self.economy = EconomyManager(self.wallet, self.inventory, self.reputation)
        self.crafting = CraftingManager(self.inventory)
        self.quest_log = QuestLog()
        self.quest_tracker = QuestTracker(self.quest_log)
        self.save_manager = SaveManager("saves")

        self.camera = Camera2D(1280, 720)
        self.camera.follow(self.player.transform.position)
        self.camera.position = self.camera.target_position
        self.hud = GameHUD(self.player, self.quest_log, self.world, self.combat_manager)

        self._seed_starter_content()
        self.last_tick = time.perf_counter()

    def _seed_starter_content(self):
        sword = ItemDatabase.get_item("iron_shortsword") or ItemDatabase.get_item("rusty_sword")
        if sword:
            self.equipment.equip(sword) # type: ignore

        pot = ItemDatabase.get_item("minor_healing_potion")
        if pot:
            self.inventory.add_item(pot, 5)

        pot2 = ItemDatabase.get_item("stamina_draught")
        if pot2:
            self.inventory.add_item(pot2, 3)

        self.quest_log.start_quest("main_01_gathering_storm")

        for npc in NPCRegistry.get_all_npcs():
            self.entity_manager.spawn(npc)

        for i in range(6):
            goblin = EnemyFactory.create_goblin_skirmisher(self.combat_manager)
            goblin.transform.position = Vector2(300 + (i % 3) * 90, 520 + (i // 3) * 70)
            self.entity_manager.spawn(goblin)

    def tick_and_get_state(self):
        with self.lock:
            now = time.perf_counter()
            dt = min(0.05, max(0.001, now - self.last_tick))
            self.last_tick = now

            self.player.update(dt)
            self.entity_manager.update(dt)
            self.combat_manager.update(dt)
            self.world.update(dt)
            self.camera.follow(self.player.transform.position)
            self.camera.update(dt)

            v_rect = self.camera.viewport_rect
            tilemap = self.world.tilemap
            ts = tilemap.tile_size

            min_gx = max(0, int(v_rect.left // ts))
            max_gx = min(tilemap.width - 1, int(v_rect.right // ts) + 1)
            min_gy = max(0, int(v_rect.top // ts))
            max_gy = min(tilemap.height - 1, int(v_rect.bottom // ts) + 1)

            tiles = []
            for gy in range(min_gy, max_gy + 1):
                for gx in range(min_gx, max_gx + 1):
                    g_tile = tilemap.get_tile(gx, gy, layer="ground")
                    o_tile = tilemap.get_tile(gx, gy, layer="object")
                    world_p = tilemap.grid_to_world_center(gx, gy)
                    sp = self.camera.world_to_screen(world_p)
                    tiles.append({
                        "x": round(sp.x - ts*0.5),
                        "y": round(sp.y - ts*0.5),
                        "g_id": g_tile.value if g_tile else "grass",
                        "g_color": TileRegistry.get(g_tile).color_hex if g_tile else "#2E7D32",
                        "o_id": o_tile.value if o_tile else None,
                        "o_color": TileRegistry.get(o_tile).color_hex if o_tile else None,
                    })

            entities = []
            nearby_prompt = None

            for e in self.entity_manager.entities.values():
                if not e.is_alive:
                    continue

                dist_to_player = self.player.transform.position.distance_to(e.transform.position)
                if dist_to_player < 60 and e != self.player:
                    if e.has_tag("npc"):
                        nearby_prompt = f"Press [E] or Click to Talk to {e.name}"
                    elif e.has_tag("interactable"):
                        nearby_prompt = f"Press [E] or Click to Interact with {e.name}"

                if not v_rect.intersects(e.bounding_box):
                    continue

                sp = self.camera.world_to_screen(e.transform.position)
                
                # Determine avatar type
                avatar = "unknown"
                if e.has_tag("player"):
                    avatar = "player"
                elif e.id == "npc_elder_cedric" or "Elder" in e.name:
                    avatar = "elder"
                elif e.id == "npc_blacksmith_torren" or "Blacksmith" in e.name:
                    avatar = "blacksmith"
                elif e.id == "npc_herbalist_moira" or "Herbalist" in e.name:
                    avatar = "herbalist"
                elif e.has_tag("tier_major_boss"):
                    avatar = "boss"
                elif e.has_tag("enemy"):
                    avatar = "goblin"
                elif e.has_tag("interactable"):
                    if "Chest" in e.name or "Cache" in e.name:
                        avatar = "chest"
                    elif "Campfire" in e.name:
                        avatar = "campfire"
                    elif "Waystone" in e.name or "Portal" in e.name:
                        avatar = "portal"
                    else:
                        avatar = "chest"

                hp_ratio = 1.0
                if hasattr(e, "stats"):
                    max_hp = e.stats.get_stat(StatType.MAX_HEALTH)
                    hp_ratio = e.stats.current_health / max(1.0, max_hp)

                facing = "DOWN"
                if hasattr(e, "facing"):
                    facing = e.facing.value

                entities.append({
                    "id": e.id,
                    "name": e.name,
                    "avatar": avatar,
                    "x": round(sp.x),
                    "y": round(sp.y),
                    "w": e.width,
                    "h": e.height,
                    "facing": facing,
                    "hp_ratio": hp_ratio
                })

            projectiles = []
            for p in self.combat_manager.projectiles:
                sp = self.camera.world_to_screen(p.transform.position)
                projectiles.append({
                    "x": round(sp.x),
                    "y": round(sp.y),
                    "color": p.particle_color
                })

            texts = []
            for ft in self.combat_manager.floating_texts:
                sp = self.camera.world_to_screen(ft.position)
                texts.append({
                    "x": round(sp.x),
                    "y": round(sp.y),
                    "text": ft.text,
                    "color": ft.color
                })

            # Formulate current tutorial objective
            current_objective = "Explore the realm of Oakhaven Vale."
            active_q = list(self.quest_log.active_quests.values())
            if active_q:
                q = active_q[0]
                stage = q.current_stage
                if stage and stage.objectives:
                    obj = stage.objectives[0]
                    current_objective = f"{obj.description} ({obj.current_count}/{obj.target_count})"

            inv_items = []
            for idx, slot in enumerate(self.inventory.slots):
                if slot:
                    inv_items.append({
                        "slot_index": idx,
                        "id": slot.item.id,
                        "name": slot.item.name,
                        "qty": slot.quantity,
                        "category": slot.item.category.value,
                        "rarity": slot.item.rarity.value,
                        "desc": slot.item.description
                    })

            equip_map = {}
            for slot_enum in EquipSlot:
                item = self.equipment.get_equipped(slot_enum)
                equip_map[slot_enum.value] = {
                    "name": item.name if item else "Empty",
                    "id": item.id if item else None
                }

            # Minimap coordinates
            mm_entities = []
            for e in self.entity_manager.entities.values():
                if not e.is_alive:
                    continue
                e_type = "other"
                if e == self.player:
                    e_type = "player"
                elif e.has_tag("enemy"):
                    e_type = "enemy"
                elif e.has_tag("npc"):
                    e_type = "npc"
                elif e.has_tag("interactable"):
                    e_type = "chest"
                mm_entities.append({
                    "type": e_type,
                    "x": round(e.transform.position.x / (tilemap.width * ts) * 140),
                    "y": round(e.transform.position.y / (tilemap.height * ts) * 140)
                })

            return {
                "tiles": tiles,
                "entities": entities,
                "projectiles": projectiles,
                "floating_texts": texts,
                "hud": self.hud.get_hud_state(),
                "objective_hint": current_objective,
                "nearby_prompt": nearby_prompt,
                "minimap": mm_entities,
                "inventory": inv_items,
                "equipment": equip_map,
                "wallet": {"gold": self.wallet.gold, "shards": self.wallet.astral_shards},
                "stats": {
                    "str": self.player.stats.get_stat(StatType.STRENGTH),
                    "agi": self.player.stats.get_stat(StatType.AGILITY),
                    "arc": self.player.stats.get_stat(StatType.ARCANA),
                    "end": self.player.stats.get_stat(StatType.ENDURANCE),
                    "patk": self.player.stats.get_stat(StatType.PHYSICAL_ATTACK),
                    "pdef": self.player.stats.get_stat(StatType.PHYSICAL_DEFENSE),
                    "unallocated": self.player.progression.unallocated_stat_points
                },
                "dialogue": {
                    "active": self.dialogue_manager.is_in_dialogue,
                    "speaker": self.dialogue_manager.current_node.speaker_name if self.dialogue_manager.current_node else "",
                    "text": self.dialogue_manager.current_node.text if self.dialogue_manager.current_node else "",
                    "choices": [c.text for c in self.dialogue_manager.get_valid_choices()] if self.dialogue_manager.is_in_dialogue else []
                }
            }

    def handle_input(self, action_type: str, action_key: str, data: any = None):
        with self.lock:
            k = action_key.lower() if action_key else ""

            if action_type == "keydown":
                if k in ("w", "arrowup"):
                    self.player.controller.press_action(InputAction.MOVE_UP)
                elif k in ("s", "arrowdown"):
                    self.player.controller.press_action(InputAction.MOVE_DOWN)
                elif k in ("a", "arrowleft"):
                    self.player.controller.press_action(InputAction.MOVE_LEFT)
                elif k in ("d", "arrowright"):
                    self.player.controller.press_action(InputAction.MOVE_RIGHT)
                elif k in ("shift", "shiftleft", "shiftright"):
                    self.player.controller.press_action(InputAction.SPRINT)
                elif k == " ":
                    self.player.controller.press_action(InputAction.DODGE_ROLL)
                elif k in ("j", "f"):
                    self.combat_manager.trigger_attack(self.player, "slash")
                elif k == "1":
                    self.combat_manager.trigger_attack(self.player, "flame_burst")
                elif k == "2":
                    self.combat_manager.trigger_attack(self.player, "whirlwind_cleave")
                elif k == "3":
                    self.combat_manager.trigger_attack(self.player, "shadow_step")
                elif k == "4":
                    self.combat_manager.trigger_attack(self.player, "frost_nova")
                elif k == "e":
                    self._handle_interact()

            elif action_type == "keyup":
                if k in ("w", "arrowup"):
                    self.player.controller.release_action(InputAction.MOVE_UP)
                elif k in ("s", "arrowdown"):
                    self.player.controller.release_action(InputAction.MOVE_DOWN)
                elif k in ("a", "arrowleft"):
                    self.player.controller.release_action(InputAction.MOVE_LEFT)
                elif k in ("d", "arrowright"):
                    self.player.controller.release_action(InputAction.MOVE_RIGHT)
                elif k in ("shift", "shiftleft", "shiftright"):
                    self.player.controller.release_action(InputAction.SPRINT)
                elif k == " ":
                    self.player.controller.release_action(InputAction.DODGE_ROLL)

            elif action_type == "btn_action":
                if k == "attack":
                    self.combat_manager.trigger_attack(self.player, "slash")
                elif k == "roll":
                    self.player.controller.press_action(InputAction.DODGE_ROLL)
                    self.player.controller.release_action(InputAction.DODGE_ROLL)
                elif k == "ability_1":
                    self.combat_manager.trigger_attack(self.player, "flame_burst")
                elif k == "ability_2":
                    self.combat_manager.trigger_attack(self.player, "whirlwind_cleave")
                elif k == "ability_3":
                    self.combat_manager.trigger_attack(self.player, "shadow_step")
                elif k == "ability_4":
                    self.combat_manager.trigger_attack(self.player, "frost_nova")
                elif k == "interact":
                    self._handle_interact()

            elif action_type == "use_item":
                slot_idx = int(action_key)
                if 0 <= slot_idx < len(self.inventory.slots):
                    slot = self.inventory.slots[slot_idx]
                    if slot:
                        if isinstance(slot.item, Consumable):
                            slot.item.use(self.player)
                            self.inventory.remove_item(slot.item.id, 1)
                        elif isinstance(slot.item, Equipment):
                            self.equipment.equip(slot.item)

            elif action_type == "dialogue_choice":
                idx = int(action_key)
                self.dialogue_manager.select_choice(idx)

            elif action_type == "click":
                if data and "x" in data and "y" in data:
                    world_pos = self.camera.screen_to_world(Vector2(data["x"], data["y"]))
                    self.combat_manager.trigger_attack(self.player, "slash", target_pos=world_pos)

    def _handle_interact(self):
        if not self.dialogue_manager.is_in_dialogue:
            for npc in self.entity_manager.get_by_tag("npc"):
                if hasattr(npc, "can_talk_to") and npc.can_talk_to(self.player):
                    if npc.dialogue_tree_id:
                        self.dialogue_manager.start_dialogue(npc.dialogue_tree_id, self)
                        self.quest_tracker.talk_to_npc(npc.id)
                        return

            for obj in self.world.interactables:
                if obj.can_interact(self.player):
                    obj.interact(self.player)
                    return


_game_instance = WebGameInstance()

HTML_PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mythic Realms - 2D Open World RPG</title>
    <style>
        :root {
            --gold: #FFD700;
            --gold-border: #D4AF37;
            --bg-dark: #0f121d;
            --panel-bg: rgba(18, 24, 38, 0.96);
            --accent-blue: #2979FF;
            --accent-red: #FF3D00;
            --accent-green: #00E676;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; user-select: none; }
        body { background: #07080c; color: #fff; font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; display: flex; flex-direction: column; align-items: center; justify-content: center; height: 100vh; overflow: hidden; }
        
        /* Top Navigation Header */
        #top-header { width: 1280px; display: flex; justify-content: space-between; align-items: center; padding: 6px 12px; margin-bottom: 6px; background: var(--panel-bg); border: 1px solid #2d3852; border-radius: 8px; font-size: 14px; }
        .nav-btn-group { display: flex; gap: 8px; }
        .nav-btn { background: #1f283d; border: 1px solid #3d4f75; color: #fff; padding: 6px 12px; border-radius: 6px; cursor: pointer; font-size: 13px; font-weight: bold; transition: all 0.2s; display: flex; align-items: center; gap: 5px; }
        .nav-btn:hover { background: #324367; border-color: var(--gold); color: var(--gold); transform: translateY(-1px); }
        
        /* Main Game Screen */
        #game-frame { position: relative; width: 1280px; height: 680px; box-shadow: 0 15px 50px rgba(0,0,0,0.95); border: 2px solid var(--gold-border); border-radius: 10px; overflow: hidden; background: #141721; }
        canvas { width: 1280px; height: 680px; display: block; cursor: crosshair; }

        /* Objective Banner */
        #objective-banner { position: absolute; top: 15px; left: 50%; transform: translateX(-50%); background: rgba(10, 14, 24, 0.9); border: 1px solid var(--gold-border); border-radius: 20px; padding: 6px 20px; font-size: 13px; font-weight: bold; color: var(--gold); box-shadow: 0 4px 15px rgba(0,0,0,0.8); z-index: 10; display: flex; align-items: center; gap: 8px; }

        /* Interaction Prompt Tooltip */
        #interaction-prompt { display: none; position: absolute; bottom: 120px; left: 50%; transform: translateX(-50%); background: rgba(255, 215, 0, 0.95); color: #000; font-weight: bold; font-size: 14px; padding: 8px 18px; border-radius: 20px; box-shadow: 0 4px 20px rgba(0,0,0,0.9); z-index: 15; animation: pulse 1s infinite alternate; }
        @keyframes pulse { from { transform: translateX(-50%) scale(1); } to { transform: translateX(-50%) scale(1.06); } }

        /* Minimap Radar */
        #minimap-box { position: absolute; top: 15px; right: 15px; width: 140px; height: 140px; background: rgba(10, 12, 18, 0.85); border: 2px solid var(--gold-border); border-radius: 8px; z-index: 10; overflow: hidden; }

        /* Onscreen Touch / Quick Action Buttons */
        #onscreen-actions { position: absolute; bottom: 20px; right: 25px; display: flex; gap: 10px; z-index: 20; }
        .action-circle-btn { width: 56px; height: 56px; border-radius: 50%; background: radial-gradient(circle, #2d3b59 0%, #172033 100%); border: 2px solid var(--gold-border); color: #fff; font-size: 18px; display: flex; flex-direction: column; align-items: center; justify-content: center; cursor: pointer; box-shadow: 0 4px 12px rgba(0,0,0,0.8); transition: 0.15s; }
        .action-circle-btn span { font-size: 9px; color: var(--gold); font-weight: bold; }
        .action-circle-btn:hover { transform: scale(1.08); border-color: #fff; background: radial-gradient(circle, #3d507a 0%, #202c45 100%); }
        .action-circle-btn:active { transform: scale(0.95); }

        /* Modals & Dialogues */
        .modal { display: none; position: absolute; top: 40px; left: 160px; right: 160px; bottom: 60px; background: var(--panel-bg); border: 2px solid var(--gold-border); border-radius: 12px; padding: 24px; box-shadow: 0 15px 50px rgba(0,0,0,0.98); z-index: 100; overflow-y: auto; }
        .modal-header { font-size: 22px; font-weight: bold; color: var(--gold); border-bottom: 1px solid #3a4768; padding-bottom: 10px; margin-bottom: 16px; display: flex; justify-content: space-between; align-items: center; }
        .close-btn { cursor: pointer; color: #ff5252; font-size: 20px; font-weight: bold; }
        .close-btn:hover { color: #fff; }

        /* Dialogue Modal */
        #dialogue-modal { display: none; position: absolute; bottom: 20px; left: 140px; right: 140px; background: rgba(14, 18, 30, 0.98); border: 2px solid var(--gold-border); border-radius: 10px; padding: 20px; box-shadow: 0 8px 35px rgba(0,0,0,0.95); z-index: 120; }
        #dialogue-speaker { color: var(--gold); font-size: 19px; font-weight: bold; margin-bottom: 8px; }
        #dialogue-text { font-size: 15px; line-height: 1.5; margin-bottom: 16px; color: #EEE; }
        .choice-btn { display: block; width: 100%; text-align: left; background: #1f273b; border: 1px solid #3e4d70; color: #fff; padding: 10px 16px; margin-top: 8px; border-radius: 6px; cursor: pointer; font-size: 14px; transition: 0.15s; }
        .choice-btn:hover { background: #2f3b59; border-color: var(--gold); color: var(--gold); }

        /* Inventory Grid */
        .grid-container { display: grid; grid-template-columns: repeat(5, 1fr); gap: 12px; margin-top: 15px; }
        .grid-slot { background: #1e263a; border: 1px solid #3b4b70; border-radius: 8px; padding: 12px; min-height: 80px; display: flex; flex-direction: column; justify-content: space-between; font-size: 13px; cursor: pointer; transition: 0.15s; }
        .grid-slot:hover { border-color: var(--gold); background: #2a3550; }
    </style>
</head>
<body>
    <div id="top-header">
        <div style="font-weight:bold; color:var(--gold); font-size:16px;">⚔️ MYTHIC REALMS</div>
        <div class="nav-btn-group">
            <button class="nav-btn" onclick="toggleModal('inventory-modal')">🎒 Bag (I)</button>
            <button class="nav-btn" onclick="toggleModal('quest-modal')">📜 Quests (Q)</button>
            <button class="nav-btn" onclick="toggleModal('guide-modal')">📖 How to Play (H)</button>
            <button class="nav-btn" onclick="toggleAudio()" id="audio-toggle-btn">🔊 Audio: ON</button>
        </div>
    </div>

    <div id="game-frame">
        <canvas id="viewport" width="1280" height="680"></canvas>

        <!-- Current Objective Header -->
        <div id="objective-banner">
            <span>🎯</span>
            <span id="objective-text">Walk up to Elder Cedric and press [E] to talk!</span>
        </div>

        <!-- Interaction Tooltip -->
        <div id="interaction-prompt">Press [E] to Interact</div>

        <!-- Minimap Radar -->
        <div id="minimap-box">
            <canvas id="minimap-canvas" width="140" height="140"></canvas>
        </div>

        <!-- Onscreen Action Buttons -->
        <div id="onscreen-actions">
            <button class="action-circle-btn" onclick="sendAction('attack')" title="Attack (J / Left Click)">
                ⚔️<span>Attack</span>
            </button>
            <button class="action-circle-btn" onclick="sendAction('roll')" title="Dodge Roll (Space)">
                🛡️<span>Roll</span>
            </button>
            <button class="action-circle-btn" onclick="sendAction('ability_1')" title="Flame Burst (1)">
                🔥<span>Fire</span>
            </button>
            <button class="action-circle-btn" onclick="sendAction('ability_2')" title="Whirlwind Cleave (2)">
                🌀<span>Spin</span>
            </button>
            <button class="action-circle-btn" onclick="sendAction('ability_3')" title="Shadow Step (3)">
                ⚡<span>Dash</span>
            </button>
            <button class="action-circle-btn" onclick="sendAction('ability_4')" title="Frost Nova (4)">
                ❄️<span>Freeze</span>
            </button>
            <button class="action-circle-btn" onclick="sendAction('interact')" title="Interact / Talk (E)">
                💬<span>Talk</span>
            </button>
        </div>

        <!-- Dialogue Modal -->
        <div id="dialogue-modal">
            <div id="dialogue-speaker">Speaker Name</div>
            <div id="dialogue-text">Conversation dialogue message...</div>
            <div id="dialogue-choices"></div>
        </div>

        <!-- Inventory Modal (Key: I) -->
        <div id="inventory-modal" class="modal">
            <div class="modal-header">
                <span>🎒 Inventory & Equipment</span>
                <span class="close-btn" onclick="toggleModal('inventory-modal')">✕</span>
            </div>
            <div style="display:flex; justify-content:space-between; color:var(--gold); margin-bottom:12px; font-weight:bold;">
                <span id="gold-display">Gold: 250g | Astral Shards: 0</span>
                <span style="font-size:12px; color:#aaa;">Click a potion to drink, or weapon to equip</span>
            </div>
            <div class="grid-container" id="inventory-grid"></div>
        </div>

        <!-- Quest Journal Modal (Key: Q) -->
        <div id="quest-modal" class="modal">
            <div class="modal-header">
                <span>📜 Quest Journal</span>
                <span class="close-btn" onclick="toggleModal('quest-modal')">✕</span>
            </div>
            <div id="quest-list-content">
                <div style="background:#1b2336; border:1px solid #3b496c; border-radius:8px; padding:16px; margin-bottom:12px;">
                    <h3 style="color:var(--gold); margin-bottom:6px;">Act I: The Gathering Storm</h3>
                    <p style="color:#ccc; font-size:14px; margin-bottom:10px;">The village of Oakhaven is endangered by goblin raiding parties empowered by a dark corrupting force in the woods.</p>
                    <ul style="list-style:none; padding-left:5px; font-size:14px;">
                        <li style="color:#00E676; margin-bottom:4px;">✓ Speak with Elder Cedric in Oakhaven Village</li>
                        <li style="color:#FFD700; margin-bottom:4px;">○ Defeat Goblin Skirmishers (0/5)</li>
                        <li style="color:#aaa;">○ Investigate the Corrupted Gate in the Whispering Woods</li>
                    </ul>
                </div>
            </div>
        </div>

        <!-- How to Play / Guide Modal (Key: H) -->
        <div id="guide-modal" class="modal">
            <div class="modal-header">
                <span>📖 How to Play Mythic Realms</span>
                <span class="close-btn" onclick="toggleModal('guide-modal')">✕</span>
            </div>
            <div style="display:grid; grid-template-columns:1fr 1fr; gap:20px; font-size:14px; line-height:1.6;">
                <div style="background:#1c2538; padding:16px; border-radius:8px; border:1px solid #364669;">
                    <h3 style="color:var(--gold); margin-bottom:8px;">🎮 Movement & Controls</h3>
                    <p>• <strong>W, A, S, D</strong> : Move your Hero in 4 directions</p>
                    <p>• <strong>Shift</strong> : Sprint faster (consumes stamina)</p>
                    <p>• <strong>Spacebar</strong> : Dodge roll with invulnerability</p>
                    <p>• <strong>E</strong> : Talk to NPCs, open chests, use campfires</p>
                    <p>• <strong>I</strong> : Open Inventory & drink potions</p>
                    <p>• <strong>Q</strong> : Open Quest Journal</p>
                </div>
                <div style="background:#1c2538; padding:16px; border-radius:8px; border:1px solid #364669;">
                    <h3 style="color:var(--gold); margin-bottom:8px;">⚔️ Combat & Spells</h3>
                    <p>• <strong>J / Click</strong> : Primary Sword Slash</p>
                    <p>• <strong>1</strong> : Flame Burst (Ranged Fireball)</p>
                    <p>• <strong>2</strong> : Whirlwind Cleave (360° AoE Spin)</p>
                    <p>• <strong>3</strong> : Shadow Step (Teleport Dash)</p>
                    <p>• <strong>4</strong> : Frost Nova (Freeze all enemies for 2.5s)</p>
                </div>
            </div>
        </div>
    </div>

    <script>
        const canvas = document.getElementById('viewport');
        const ctx = canvas.getContext('2d');
        const mmCanvas = document.getElementById('minimap-canvas');
        const mmCtx = mmCanvas.getContext('2d');

        const dModal = document.getElementById('dialogue-modal');
        const dSpeaker = document.getElementById('dialogue-speaker');
        const dText = document.getElementById('dialogue-text');
        const dChoices = document.getElementById('dialogue-choices');
        const objText = document.getElementById('objective-text');
        const promptBox = document.getElementById('interaction-prompt');

        let soundEnabled = true;
        let audioCtx = null;

        function initAudio() {
            if (!audioCtx) {
                audioCtx = new (window.AudioContext || window.webkitAudioContext)();
            }
        }

        function playSound(type) {
            if (!soundEnabled) return;
            try {
                initAudio();
                const osc = audioCtx.createOscillator();
                const gain = audioCtx.createGain();
                osc.connect(gain);
                gain.connect(audioCtx.destination);
                const now = audioCtx.currentTime;

                if (type === 'slash') {
                    osc.type = 'sawtooth';
                    osc.frequency.setValueAtTime(320, now);
                    osc.frequency.exponentialRampToValueAtTime(80, now + 0.12);
                    gain.gain.setValueAtTime(0.25, now);
                    gain.gain.exponentialRampToValueAtTime(0.01, now + 0.12);
                    osc.start(now);
                    osc.stop(now + 0.12);
                } else if (type === 'fire') {
                    osc.type = 'triangle';
                    osc.frequency.setValueAtTime(150, now);
                    osc.frequency.linearRampToValueAtTime(450, now + 0.18);
                    gain.gain.setValueAtTime(0.3, now);
                    gain.gain.exponentialRampToValueAtTime(0.01, now + 0.18);
                    osc.start(now);
                    osc.stop(now + 0.18);
                } else if (type === 'freeze') {
                    osc.type = 'sine';
                    osc.frequency.setValueAtTime(600, now);
                    osc.frequency.exponentialRampToValueAtTime(1200, now + 0.25);
                    gain.gain.setValueAtTime(0.2, now);
                    gain.gain.exponentialRampToValueAtTime(0.01, now + 0.25);
                    osc.start(now);
                    osc.stop(now + 0.25);
                }
            } catch(e) {}
        }

        function toggleAudio() {
            soundEnabled = !soundEnabled;
            document.getElementById('audio-toggle-btn').innerText = soundEnabled ? '🔊 Audio: ON' : '🔈 Audio: OFF';
        }

        function toggleModal(id) {
            const m = document.getElementById(id);
            m.style.display = (m.style.display === 'block') ? 'none' : 'block';
        }

        async function sendInput(type, key, data = null) {
            try {
                await fetch('/api/input', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify({ type, key, data })
                });
            } catch(e) {}
        }

        function sendAction(actionKey) {
            if (actionKey === 'attack') playSound('slash');
            else if (actionKey === 'ability_1') playSound('fire');
            else if (actionKey === 'ability_4') playSound('freeze');
            sendInput('btn_action', actionKey);
        }

        async function useItem(slotIdx) {
            await sendInput('use_item', slotIdx.toString());
            toggleModal('inventory-modal');
        }

        window.addEventListener('keydown', (e) => {
            const k = e.key.toLowerCase();
            if (k === 'i') toggleModal('inventory-modal');
            else if (k === 'q') toggleModal('quest-modal');
            else if (k === 'h') toggleModal('guide-modal');
            else {
                if (k === 'j' || k === 'f') playSound('slash');
                else if (k === '1') playSound('fire');
                else if (k === '4') playSound('freeze');
                sendInput('keydown', e.key);
            }
        });

        window.addEventListener('keyup', (e) => {
            sendInput('keyup', e.key);
        });

        canvas.addEventListener('mousedown', (e) => {
            const rect = canvas.getBoundingClientRect();
            const x = (e.clientX - rect.left) * (canvas.width / rect.width);
            const y = (e.clientY - rect.top) * (canvas.height / rect.height);
            playSound('slash');
            sendInput('click', 'click', { x, y });
        });

        // Main Rendering Routine
        function drawAvatar(ctx, x, y, avatar, facing, w, h) {
            ctx.save();
            ctx.translate(x, y);

            if (avatar === 'player') {
                // Knight Body
                ctx.fillStyle = '#2979FF';
                ctx.beginPath();
                ctx.arc(0, 0, 16, 0, Math.PI * 2);
                ctx.fill();
                ctx.strokeStyle = '#FFD700';
                ctx.lineWidth = 3;
                ctx.stroke();

                // Shield
                ctx.fillStyle = '#C0C0C0';
                ctx.fillRect(-18, -6, 6, 12);

                // Sword Blade
                ctx.fillStyle = '#E0E0E0';
                if (facing === 'RIGHT') ctx.fillRect(12, -4, 16, 4);
                else if (facing === 'LEFT') ctx.fillRect(-28, -4, 16, 4);
                else if (facing === 'UP') ctx.fillRect(-2, -28, 4, 16);
                else ctx.fillRect(-2, 12, 4, 16);

            } else if (avatar === 'elder') {
                // Golden Wizard Robe
                ctx.fillStyle = '#FFB300';
                ctx.beginPath();
                ctx.arc(0, 0, 16, 0, Math.PI * 2);
                ctx.fill();
                ctx.strokeStyle = '#FFFFFF';
                ctx.lineWidth = 2;
                ctx.stroke();
                // Wizard Staff
                ctx.fillStyle = '#8D6E63';
                ctx.fillRect(12, -18, 4, 32);
                ctx.fillStyle = '#00E676';
                ctx.beginPath();
                ctx.arc(14, -18, 5, 0, Math.PI*2);
                ctx.fill();

            } else if (avatar === 'blacksmith') {
                ctx.fillStyle = '#D84315';
                ctx.beginPath();
                ctx.arc(0, 0, 16, 0, Math.PI * 2);
                ctx.fill();
                ctx.strokeStyle = '#424242';
                ctx.lineWidth = 3;
                ctx.stroke();
                // Hammer
                ctx.fillStyle = '#757575';
                ctx.fillRect(10, -12, 8, 8);

            } else if (avatar === 'herbalist') {
                ctx.fillStyle = '#2E7D32';
                ctx.beginPath();
                ctx.arc(0, 0, 15, 0, Math.PI * 2);
                ctx.fill();
                ctx.strokeStyle = '#81C784';
                ctx.lineWidth = 2;
                ctx.stroke();

            } else if (avatar === 'goblin') {
                // Goblin Monster
                ctx.fillStyle = '#D50000';
                ctx.beginPath();
                ctx.arc(0, 0, 14, 0, Math.PI * 2);
                ctx.fill();
                ctx.strokeStyle = '#000';
                ctx.lineWidth = 2;
                ctx.stroke();
                // Red glowing eyes
                ctx.fillStyle = '#FFEB3B';
                ctx.beginPath();
                ctx.arc(-4, -3, 3, 0, Math.PI*2);
                ctx.arc(4, -3, 3, 0, Math.PI*2);
                ctx.fill();

            } else if (avatar === 'chest') {
                // Wooden Chest
                ctx.fillStyle = '#8D6E63';
                ctx.fillRect(-16, -12, 32, 24);
                ctx.strokeStyle = '#FFD700';
                ctx.lineWidth = 2;
                ctx.strokeRect(-16, -12, 32, 24);
                ctx.fillStyle = '#FFD700';
                ctx.fillRect(-4, -2, 8, 6);

            } else if (avatar === 'campfire') {
                ctx.fillStyle = '#5D4037';
                ctx.fillRect(-12, -4, 24, 8);
                ctx.fillStyle = '#FF3D00';
                ctx.beginPath();
                ctx.arc(0, -6, 10, 0, Math.PI*2);
                ctx.fill();
                ctx.fillStyle = '#FFEA00';
                ctx.beginPath();
                ctx.arc(0, -6, 5, 0, Math.PI*2);
                ctx.fill();

            } else {
                ctx.fillStyle = '#9C27B0';
                ctx.beginPath();
                ctx.arc(0, 0, 15, 0, Math.PI * 2);
                ctx.fill();
            }

            ctx.restore();
        }

        async function pollStateLoop() {
            try {
                const res = await fetch('/api/state');
                if (res.ok) {
                    const state = await res.json();
                    renderGame(state);
                }
            } catch (err) {}
            setTimeout(pollStateLoop, 30);
        }

        function renderGame(state) {
            if (!state) return;

            // 1. Clear Viewport
            ctx.fillStyle = '#0f131d';
            ctx.fillRect(0, 0, canvas.width, canvas.height);

            // 2. Draw World Tiles
            for (const t of state.tiles) {
                ctx.fillStyle = t.g_color;
                ctx.fillRect(t.x, t.y, 32, 32);
                if (t.o_color) {
                    ctx.fillStyle = t.o_color;
                    ctx.fillRect(t.x, t.y, 32, 32);
                    ctx.strokeStyle = '#0a0d14';
                    ctx.strokeRect(t.x, t.y, 32, 32);
                }
            }

            // 3. Draw Entities & Avatars
            for (const e of state.entities) {
                drawAvatar(ctx, e.x, e.y, e.avatar, e.facing, e.w, e.h);

                // Name Plate
                ctx.fillStyle = '#FFFFFF';
                ctx.font = 'bold 12px Arial';
                ctx.textAlign = 'center';
                ctx.fillText(e.name, e.x, e.y - 24);

                // HP Bar
                if (e.hp_ratio !== undefined && e.avatar !== 'chest' && e.avatar !== 'campfire') {
                    ctx.fillStyle = '#1c202b';
                    ctx.fillRect(e.x - 18, e.y - 20, 36, 5);
                    ctx.fillStyle = (e.avatar === 'goblin') ? '#FF3D00' : '#00E676';
                    ctx.fillRect(e.x - 18, e.y - 20, 36 * Math.max(0, Math.min(1, e.hp_ratio)), 5);
                }
            }

            // 4. Draw Projectiles
            for (const p of state.projectiles) {
                ctx.fillStyle = p.color || '#FF5722';
                ctx.beginPath();
                ctx.arc(p.x, p.y, 7, 0, Math.PI * 2);
                ctx.fill();
                ctx.strokeStyle = '#FFEB3B';
                ctx.lineWidth = 2;
                ctx.stroke();
            }

            // 5. Floating Damage Text
            ctx.font = 'bold 16px Arial';
            for (const ft of state.floating_texts) {
                ctx.fillStyle = ft.color;
                ctx.textAlign = 'center';
                ctx.fillText(ft.text, ft.x, ft.y);
            }

            // 6. HUD Elements
            const hud = state.hud;
            if (hud) {
                ctx.textAlign = 'left';

                // Health Bar (Red)
                ctx.fillStyle = '#151926';
                ctx.fillRect(20, 20, 230, 20);
                ctx.fillStyle = '#FF1744';
                ctx.fillRect(20, 20, 230 * hud.health.ratio, 20);
                ctx.strokeStyle = '#3d486b';
                ctx.strokeRect(20, 20, 230, 20);
                ctx.fillStyle = '#FFF';
                ctx.font = 'bold 11px Arial';
                ctx.fillText(`HEALTH : ${Math.round(hud.health.current)} / ${Math.round(hud.health.max)}`, 75, 35);

                // Stamina Bar (Green)
                ctx.fillStyle = '#151926';
                ctx.fillRect(20, 44, 230, 14);
                ctx.fillStyle = '#00E676';
                ctx.fillRect(20, 44, 230 * hud.stamina.ratio, 14);

                // Mana Bar (Blue)
                ctx.fillStyle = '#151926';
                ctx.fillRect(20, 62, 230, 14);
                ctx.fillStyle = '#2979FF';
                ctx.fillRect(20, 62, 230 * hud.mana.ratio, 14);

                // Level / Region Info
                ctx.fillStyle = '#FFD700';
                ctx.font = 'bold 13px Arial';
                ctx.fillText(`⭐ Level ${hud.level}  |  🏰 ${hud.region_name}  |  ☀️ ${hud.time_str}`, 20, 100);
            }

            // 7. Update Objective & Interaction Tooltips
            if (state.objective_hint) {
                objText.innerText = state.objective_hint;
            }
            if (state.nearby_prompt) {
                promptBox.style.display = 'block';
                promptBox.innerText = state.nearby_prompt;
            } else {
                promptBox.style.display = 'none';
            }

            // 8. Minimap Rendering
            mmCtx.fillStyle = '#0d101a';
            mmCtx.fillRect(0, 0, mmCanvas.width, mmCanvas.height);
            if (state.minimap) {
                for (const m of state.minimap) {
                    if (m.type === 'player') mmCtx.fillStyle = '#00E676';
                    else if (m.type === 'enemy') mmCtx.fillStyle = '#FF1744';
                    else if (m.type === 'npc') mmCtx.fillStyle = '#FFD700';
                    else mmCtx.fillStyle = '#FF9100';
                    mmCtx.beginPath();
                    mmCtx.arc(m.x, m.y, (m.type==='player'? 4 : 3), 0, Math.PI*2);
                    mmCtx.fill();
                }
            }

            // 9. Dialogue Window
            if (state.dialogue && state.dialogue.active) {
                dModal.style.display = 'block';
                dSpeaker.innerText = state.dialogue.speaker;
                dText.innerText = state.dialogue.text;
                dChoices.innerHTML = '';
                state.dialogue.choices.forEach((cText, idx) => {
                    const btn = document.createElement('button');
                    btn.className = 'choice-btn';
                    btn.innerText = `${idx + 1}. ${cText}`;
                    btn.onclick = () => sendInput('dialogue_choice', idx.toString());
                    dChoices.appendChild(btn);
                });
            } else {
                dModal.style.display = 'none';
            }

            // 10. Update Inventory Modal
            if (state.inventory && document.getElementById('inventory-modal').style.display === 'block') {
                document.getElementById('gold-display').innerText = `💰 Gold: ${state.wallet.gold}g | ⭐ Astral Shards: ${state.wallet.shards}`;
                const grid = document.getElementById('inventory-grid');
                grid.innerHTML = '';
                state.inventory.forEach(item => {
                    const slot = document.createElement('div');
                    slot.className = 'grid-slot';
                    slot.innerHTML = `<strong>${item.name}</strong><span style="color:#bbb;">Qty: ${item.qty}</span><span style="color:#FFD700; font-size:10px;">${item.category}</span>`;
                    slot.onclick = () => useItem(item.slot_index);
                    grid.appendChild(slot);
                });
            }
        }

        pollStateLoop();
    </script>
</body>
</html>
"""


class MythicWebHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path in ("/", "/index.html"):
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write(HTML_PAGE.encode("utf-8"))
        elif self.path == "/api/state":
            state = _game_instance.tick_and_get_state()
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(state).encode("utf-8"))
        else:
            self.send_response(404)
            self.end_headers()

    def do_POST(self):
        if self.path == "/api/input":
            length = int(self.headers.get("Content-Length", 0))
            body = self.rfile.read(length).decode("utf-8")
            try:
                data = json.loads(body)
                _game_instance.handle_input(data.get("type"), data.get("key"), data.get("data"))
            except Exception:
                pass
            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(b'{"status":"ok"}')
        else:
            self.send_response(404)
            self.end_headers()

    def log_message(self, format, *args):
        pass


def run_web_server(port: int = 8080):
    server_address = ("", port)
    httpd = ThreadedHTTPServer(server_address, MythicWebHandler)
    print(f"[WEB] Mythic Realms Enhanced Web Game Server listening on http://localhost:{port}")
    httpd.serve_forever()


if __name__ == "__main__":
    run_web_server(8080)
