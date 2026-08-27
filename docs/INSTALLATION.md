# Installation & Setup Guide: Mythic Realms

## 1. System Requirements
- **Operating System**: Windows 10/11, Linux (Ubuntu 20.04+, Debian, Fedora, Arch), macOS 12+
- **Python Runtime**: Python 3.11 or Python 3.12+ (Tested on Python 3.12.2)
- **Memory**: 512 MB RAM minimum (Headless simulation requires < 64 MB RAM)
- **Disk Space**: 100 MB free storage

---

## 2. Installation Steps

### 2.1 Clone or Download Repository
```bash
git clone https://github.com/mythic-realms/mythic-realms.git
cd mythic-realms
```

### 2.2 Create and Activate Virtual Environment (Recommended)
**Windows (PowerShell):**
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**Linux / macOS (Bash):**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2.3 Install Dependencies
Install production and developer packages:
```bash
pip install -e ".[dev]"
```

Or install minimal dependencies directly:
```bash
pip install pillow python-dotenv tabulate pytest pytest-cov
```

---

## 3. Configuration Setup
Create a local `.env` configuration file from the template:
```bash
cp .env.example .env
```
Key configuration settings in `.env`:
- `GAME_TITLE`: Display title in window header.
- `GAME_WIDTH` / `GAME_HEIGHT`: Window resolution (Default: 1280x720).
- `GAME_TARGET_FPS`: Target frame rate (Default: 60).
- `GAME_SIMULATION_TPS`: Fixed simulation ticks per second (Default: 60).
- `LOG_LEVEL`: Logging verbosity (`DEBUG`, `INFO`, `WARNING`, `ERROR`).
- `SAVE_DIRECTORY`: Local directory for game saves (Default: `saves`).

---

## 4. Running the Game & Developer Tools

### 4.1 Launch Interactive Game
```bash
python main.py
# Or via package module runner:
python -m mythic_realms.main
```

### 4.2 Run Developer Tools
```bash
# Run codebase metrics and line counter
python -m mythic_realms.tools.cli lines

# Run cross-system database referential integrity validator
python -m mythic_realms.tools.cli validate

# Run 5,000 tick headless balance & leveling benchmark
python -m mythic_realms.tools.cli benchmark
```

### 4.3 Run Automated Test Suite
```bash
python -m pytest tests/
```
