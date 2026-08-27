# Mythic Realms

A feature-rich, modular **2D Open-World Role-Playing Game (RPG)** built from first principles in Python 3.12. Set in the fantasy realm of **Aethelgard**, the player explores 8 distinct kingdoms and wilderness regions, battles hostile monsters and multi-phase bosses, completes multi-stage narrative quests, unlocks branching talent trees, gathers resources, crafts weapons and armor, interacts with NPCs, and uncovers the secrets of the Astral Crown.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.11+](https://img.shields.io/badge/python-3.11%20%7C%203.12-blue.svg)](https://www.python.org/downloads/)
[![Tests: 27 Passed](https://img.shields.io/badge/tests-27%2F27%20passed-brightgreen.svg)]()
[![GPL / Apache Free](https://img.shields.io/badge/GPL%20%2F%20Apache-0%25%20Clean-success.svg)]()

---

## Key Features

- **Decoupled 18-Subsystem Architecture**: Built with strict separation of concerns across Core Engine, 2D Math, Entity System, Player, Combat, AI, Enemies, World, NPCs, Dialogue, Quests, Inventory, Crafting, Economy, Audio, Save System, UI, and Developer Tools.
- **Strict License Compliance**: 100% free of GPL and Apache licenses. Pure standard library and permissive MIT/BSD architecture.
- **Fixed Timestep Simulation (60 TPS)**: Accumulator physics loop ensures deterministic collision, combat, and AI execution.
- **Spatial Partitioning & Pathfinding**: Custom $O(1)$ 2D Spatial Hash Grid, continuous 2D raycasting, and 8-directional A* pathfinding.
- **Deep RPG Progression**: 50 levels of scaling, stat point allocation, 4 branching talent trees (*Warrior*, *Rogue*, *Mystic*, *Survivalist*), and dynamic status effects.
- **Multi-Phase Boss Encounters**: Stateful narrative bosses with phase shifts at health thresholds, enraged modes, and arena mechanics.
- **Living Open World**: 8 explorable regions, 24-hour day/night sun cycle, dynamic weather, interactable chests/campfires, and procedural wilderness/dungeon generators.
- **Cryptographic Save System**: Multi-slot game saves (1 to 10) with SHA-256 checksum envelopes and automatic backup recovery.
- **Developer Tooling Suite**: Built-in CLI for codebase metrics, database integrity verification, and 5,000 tick balance simulations.

---

## Quick Start

### 1. Requirements & Setup
```bash
# Clone the repository
git clone https://github.com/mythic-realms/mythic-realms.git
cd mythic-realms

# Create virtual environment
python -m venv .venv
# Activate on Windows:
.\.venv\Scripts\Activate.ps1
# Activate on Linux/macOS:
source .venv/bin/activate

# Install dependencies
pip install -e ".[dev]"
```

### 2. Launch the Game
```bash
python main.py
# Or via module execution:
python -m mythic_realms.main
```

### 3. Run Developer Tools
```bash
# Run codebase metrics and line counter
python -m mythic_realms.tools.cli lines

# Run cross-system database referential integrity validator
python -m mythic_realms.tools.cli validate

# Run 5,000 tick headless balance & leveling benchmark
python -m mythic_realms.tools.cli benchmark
```

### 4. Run Automated Test Suite
```bash
python -m pytest tests/ -v
```

---

## Player Controls

| Key | Action |
| :--- | :--- |
| `W`, `A`, `S`, `D` | 4-Directional Movement |
| `Shift` (Hold) | Sprint (Consumes Stamina) |
| `Spacebar` | Dodge Roll (Invulnerable Dash) |
| `J` / `F` / `Click` | Primary Melee Attack |
| `1` | Cast Flame Burst (Fireball) |
| `2` | Cast Whirlwind Cleave (360° Spin) |
| `3` | Cast Shadow Step (Teleport) |
| `4` | Cast Frost Nova (AoE Freeze) |
| `E` | Interact with NPCs, Chests & Campfires |
| `I` / `Tab` | Inventory & Equipment |
| `Q` | Quest Journal |
| `K` | Skill & Talent Trees |
| `Escape` | Pause Menu |

---

## Documentation

Detailed technical documentation is available in the [`docs/`](docs/) directory:
- [Game Design Document (GDD)](docs/GDD.md)
- [Technical Architecture Document (TAD)](docs/TAD.md)
- [Installation & Setup Guide](docs/INSTALLATION.md)
- [Gameplay & Controls Guide](docs/GAMEPLAY.md)
- [Subsystem & API Reference](docs/MODULES.md)
- [License Compliance Audit](docs/LICENSES.md)
- [Security & Sensitive Data Policy](docs/SECURITY.md)
- [Testing & Quality Assurance Guide](docs/TESTING.md)
- [Known Limitations & Enhancement Roadmap](docs/LIMITATIONS_AND_ROADMAP.md)

---

## License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.
All original storyline, characters, systems, and assets were developed specifically for Mythic Realms.
