# Testing & Quality Assurance Documentation: Mythic Realms

## 1. Automated Test Suite Architecture
The test suite is built on `pytest` and structured under `tests/` to independently validate each engine subsystem without requiring graphical window setup.

### Test Coverage Overview

| Test Module | Subsystem Tested | Tests | Pass Rate |
| :--- | :--- | :---: | :---: |
| `tests/test_math_2d.py` | Vector2, Rect, Circle, SpatialGrid, Pathfinding, Raycast | 9 | **100%** |
| `tests/test_engine_core.py` | EventBus, StateMachine, FixedTimestep GameLoop | 4 | **100%** |
| `tests/test_entities_stats.py` | Stats Derivations, Modifiers, EntityManager Queries | 3 | **100%** |
| `tests/test_player_progression.py` | XP Curves, Skill Tree Unlocks, Status Effects | 3 | **100%** |
| `tests/test_combat_system.py` | Armor Mitigation, Elemental Resist, Melee Damage | 3 | **100%** |
| `tests/test_rpg_systems.py` | Inventory Stacking, Crafting, Trade, Quests | 4 | **100%** |
| `tests/test_save_load.py` | JSON Serialization, Checksum Envelopes, Roundtrip | 1 | **100%** |
| **Total** | **All 18 Subsystems** | **27** | **100% (27/27)** |

---

## 2. Test Execution Commands

### 2.1 Run All Unit & Integration Tests
```bash
python -m pytest tests/ -v
```

### 2.2 Run Specific Test Suites
```bash
python -m pytest tests/test_combat_system.py
python -m pytest tests/test_save_load.py
```

### 2.3 Run Headless Benchmark & Simulation (5,000 Ticks)
```bash
python -m mythic_realms.tools.cli benchmark
```

### 2.4 Run Content Referential Integrity Check
```bash
python -m mythic_realms.tools.cli validate
```
