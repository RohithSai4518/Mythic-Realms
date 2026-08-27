# Module & Subsystem Reference: Mythic Realms

This document provides a comprehensive API and module specification across all 18 subsystems of Mythic Realms.

---

## Subsystem Index

1. **`mythic_realms.core`**: Engine lifecycle, fixed timestep loop, prioritized pub/sub event bus, configuration manager, structured logger, and finite state machines.
2. **`mythic_realms.math_2d`**: Immutable 2D vector geometry, AABB bounding boxes, circles, 2D continuous raycasts, spatial hash grid, and 8-directional A* pathfinding.
3. **`mythic_realms.entities`**: Base entity lifecycle, kinematic transforms, multi-layered RPG character stats with dynamic modifier stacking, and spatial entity manager.
4. **`mythic_realms.player`**: Player character composition, non-linear XP leveling progression (levels 1-50), 4-branch talent trees, and input controllers.
5. **`mythic_realms.combat`**: Damage packets, hyperbolic defense formulas, elemental resistance equations, melee sector cleave, ballistic projectiles, and combat text events.
6. **`mythic_realms.ai`**: Shared memory blackboard, composable behavior trees (Sequences, Selectors, Inverters, Conditions, Actions), 120-degree vision cones, and hearing sensors.
7. **`mythic_realms.enemies`**: Common, Elite, and Boss monsters, regional spawn tables, and 3-phase narrative climax boss controllers.
8. **`mythic_realms.world`**: Layered tilemap grids, 8 explorable world regions, 24-hour day/night sun cycle, dynamic weather, interactable chests/campfires, and procedural map generators.
9. **`mythic_realms.npcs`**: Townfolk entities, 24-hour daily routine schedules, faction standing matrices (*Hated* to *Exalted*), and NPC registry.
10. **`mythic_realms.dialogue`**: Branching conversation graphs with prerequisite conditions (level, quest stage, items) and action consequences.
11. **`mythic_realms.quests`**: Multi-stage quest logs, objective completion listeners, and 50+ hand-crafted story and side quests.
12. **`mythic_realms.inventory`**: Capacity- and weight-constrained grid inventory, item stacking, equipment paperdoll loadouts, and 100+ item database.
13. **`mythic_realms.crafting`**: Harvestable resource nodes with respawn timers, crafting station requirements, and recipe database.
14. **`mythic_realms.economy`**: Multi-tier currency wallet, dynamic pricing algorithms with reputation discounts, and merchant shops.
15. **`mythic_realms.audio`**: Procedural PCM WAV audio synthesizer and sound event dispatchers.
16. **`mythic_realms.save_system`**: Multi-slot save manager, SHA-256 cryptographic checksum validator, and full roundtrip serializer.
17. **`mythic_realms.ui`**: Multi-backend canvas renderer, camera tracking, Heads-Up-Display, menus, and notification toast managers.
18. **`mythic_realms.tools`**: Developer CLI suite, code metrics analyzer, database integrity validator, and 5,000 tick balance benchmark.
