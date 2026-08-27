# Technical Architecture Document (TAD): Mythic Realms

## 1. Architectural Philosophy & Principles
Mythic Realms is built on a **Headless-First, Modular Domain Architecture** in Python 3.12. The engine decouples gameplay simulation from visual rendering, ensuring deterministic logic, zero side effects during automated testing, and multi-backend execution.

### Core Architectural Tenets
1. **Decoupled Event Bus**: Subsystems communicate asynchronously via prioritized signals without direct cross-module coupling.
2. **Fixed Timestep Simulation (60 TPS)**: Accumulator game loop guarantees repeatable physics, collision resolution, and projectile simulation independent of display FPS.
3. **Zero GPL / Zero Apache License Isolation**: Strictly uses permissive MIT/BSD components with 100% original custom math, collision, AI, and game state implementations.
4. **Data-Driven Declarative Content**: Items, recipes, attack profiles, quests, dialogue graphs, and spawn tables are fully structured in memory databases with cross-system referential validation.

---

## 2. Subsystem Hierarchy & Data Flow

```mermaid
graph TD
    Engine[Game Engine Orchestrator] --> Loop[Fixed Timestep Loop 60 TPS]
    Engine --> Events[Event Bus & Dispatcher]
    Engine --> FSM[Hierarchical State Machine]

    Engine --> World[World Simulation & Regions]
    Engine --> EntityManager[Entity Manager & Spatial Grid]
    Engine --> Combat[Combat Manager & Projectiles]
    Engine --> AI[AI Perception & Behavior Trees]
    Engine --> Player[Player Progression & Skill Trees]
    Engine --> Dialogue[Branching Dialogue Engine]
    Engine --> Quests[Quest Log & Tracker]
    Engine --> Inventory[Inventory & Equipment]
    Engine --> Crafting[Crafting & Resource Nodes]
    Engine --> Economy[Economy & Merchant Trade]
    Engine --> SaveSystem[Save Manager & Checksum Envelope]
    Engine --> UI[Canvas Renderer & Game HUD]

    EntityManager --> SpatialGrid[2D Spatial Hash Grid O(1)]
    Combat --> Formulas[Combat Damage & Mitigation Math]
    Quests --> Events
    SaveSystem --> Serializer[GameStateSerializer JSON]
```

---

## 3. Detailed Subsystem Specifications

### 3.1 `mythic_realms.core`
- **`engine.py`**: Coordinates subsystem lifecycles (`initialize`, `update`, `render`, `shutdown`).
- **`loop.py`**: Fixed accumulator timestep ($dt = 1/60s$) preventing spiral-of-death via clamping.
- **`events.py`**: Type-safe pub/sub broker with priority ordering (`CRITICAL`, `HIGH`, `NORMAL`, `LOW`, `MONITOR`) and cancellation support.
- **`state_machine.py`**: Hierarchical FSM with entry/exit callbacks and transition guards.
- **`config.py`**: Environment variables (.env), JSON configuration, and typed validation.
- **`logger.py`**: Multi-channel structured logging (`CORE`, `COMBAT`, `AI`, `WORLD`, `QUEST`, `SAVE`).

### 3.2 `mythic_realms.math_2d`
- **`vector2.py`**: Immutable-by-default 2D vector with dot, cross, lerp, normalization, angle math.
- **`rect.py`**: 2D AABB collision rectangle with intersection, containment, and union operations.
- **`circle.py`**: Circular bounding geometry for radial sweeps, perception cones, and spells.
- **`spatial_grid.py`**: Dynamic spatial hash grid partitioning continuous 2D space for $O(1)$ proximity queries.
- **`pathfinding.py`**: 8-directional A* pathfinder with terrain cost weights, corner-cutting prevention, and path smoothing.
- **`raycast.py`**: 2D continuous raycast solver against segments and AABBs.

### 3.3 `mythic_realms.entities` & `mythic_realms.player`
- **`transform.py`**: Kinematic physics integration with friction damping, acceleration, impulses, and orientation.
- **`stats.py`**: Multi-layered attribute calculator factoring base stats, attribute derivations, and temporary/permanent modifiers.
- **`progression.py`**: Non-linear XP leveling curve from level 1 to 50 with unallocated stat/skill points.
- **`skill_tree.py`**: 4 talent branches (Warrior, Rogue, Mystic, Survivalist) with prerequisites and perks.
- **`controller.py`**: Physical and virtual input dispatcher handling sprint stamina drain, dodge rolls, and attacks.

### 3.4 `mythic_realms.combat`, `ai` & `enemies`
- **`damage.py` & `formulas.py`**: Physical, elemental (Fire, Frost, Shock, Poison, Arcane), and True damage calculations with hyperbolic armor mitigation.
- **`combat_manager.py`**: Central collision-to-combat arbiter handling melee arcs, projectile collisions, and knockback impulses.
- **`behavior_tree.py`**: Composable AI Behavior Trees with Sequences, Selectors, Inverters, Conditions, and Actions.
- **`perception.py`**: Vision FOV cones (120 degrees) and acoustic hearing radii.
- **`boss.py` & `boss_encounters.py`**: Multi-phase boss encounters triggering phase shifts at HP thresholds (100%, 55%, 25%).

### 3.5 `mythic_realms.world`, `npcs`, `dialogue` & `quests`
- **`tilemap.py` & `map_generator.py`**: Layered grid maps with cellular automata wilderness and BSP dungeon generators.
- **`region.py`**: 8 distinct open-world regions with danger ratings, ambient lighting, and portal connections.
- **`environment.py`**: 24-hour world clock with cosine ambient sunlight oscillation and dynamic weather.
- **`reputation.py`**: Faction matrix modifying merchant trade markups and dialogue options.
- **`dialogue_manager.py`**: Graph-based conversation evaluator with prerequisite conditions and action consequences.
- **`quest_tracker.py`**: Event-driven quest objective updater reacting to world signals.

### 3.6 `mythic_realms.inventory`, `crafting`, `economy` & `save_system`
- **`container.py` & `equipment_slots.py`**: Grid inventory with weight limits, stack merging, and equipment paperdoll.
- **`crafting_manager.py`**: Station-based blueprint synthesis verifying material requirements.
- **`economy_manager.py`**: Buy/sell liquidation exchange with merchant inventory stocks.
- **`save_manager.py` & `validator.py`**: Multi-slot persistent JSON saves with SHA-256 checksum verification envelopes and automatic `.bak` recovery.
