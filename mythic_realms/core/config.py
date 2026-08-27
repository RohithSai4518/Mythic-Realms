"""
Mythic Realms - Configuration Manager
=====================================
Centralized, validated configuration system supporting defaults,
environment variables (.env), and runtime overrides with type casting.
"""

from dataclasses import dataclass, field
import json
import os
from pathlib import Path
from typing import Any, Dict, Optional

from mythic_realms.core.errors import ConfigError


@dataclass
class DisplayConfig:
    title: str = "Mythic Realms"
    version: str = "1.0.0"
    window_width: int = 1280
    window_height: int = 720
    target_fps: int = 60
    simulation_tps: int = 60
    fullscreen: bool = False
    render_scale: float = 1.0
    tile_size: int = 32


@dataclass
class AudioConfig:
    enabled: bool = True
    master_volume: float = 0.8
    music_volume: float = 0.7
    sfx_volume: float = 0.85
    ambience_volume: float = 0.6


@dataclass
class DebugConfig:
    debug_mode: bool = False
    log_level: str = "INFO"
    show_collision_boxes: bool = False
    show_pathfinding_grid: bool = False
    show_ai_state_overlays: bool = False
    show_fps_counter: bool = True


@dataclass
class GameplayConfig:
    difficulty_modifier: float = 1.0
    spawn_rate_multiplier: float = 1.0
    day_night_cycle_minutes: float = 20.0
    autosave_interval_seconds: float = 120.0
    max_save_slots: int = 10
    save_checksum_verification: bool = True
    save_directory: str = "saves"


@dataclass
class GameConfig:
    display: DisplayConfig = field(default_factory=DisplayConfig)
    audio: AudioConfig = field(default_factory=AudioConfig)
    debug: DebugConfig = field(default_factory=DebugConfig)
    gameplay: GameplayConfig = field(default_factory=GameplayConfig)

    @classmethod
    def load(cls, env_path: Optional[str] = None, json_path: Optional[str] = None) -> "GameConfig":
        """Load configuration prioritizing env vars, JSON config, then defaults."""
        config = cls()

        # Load from .env if present
        env_file = Path(env_path) if env_path else Path(".env")
        if env_file.exists():
            config._load_env_file(env_file)

        # Load environment variables
        config._load_from_environment()

        # Load from JSON if specified
        if json_path:
            json_file = Path(json_path)
            if json_file.exists():
                config._load_json_file(json_file)

        config.validate()
        return config

    def _load_env_file(self, path: Path) -> None:
        """Parse standard .env key=value file."""
        try:
            with open(path, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if not line or line.startswith("#"):
                        continue
                    if "=" in line:
                        key, val = line.split("=", 1)
                        key = key.strip()
                        val = val.strip().strip("\"'")
                        os.environ.setdefault(key, val)
        except Exception as e:
            raise ConfigError(f"Failed to read .env file at {path}", {"error": str(e)})

    def _load_from_environment(self) -> None:
        """Read known environment variables and apply to sub-configs."""
        # Display
        self.display.title = os.getenv("GAME_TITLE", self.display.title)
        self.display.version = os.getenv("GAME_VERSION", self.display.version)
        self.display.window_width = int(os.getenv("GAME_WIDTH", str(self.display.window_width)))
        self.display.window_height = int(os.getenv("GAME_HEIGHT", str(self.display.window_height)))
        self.display.target_fps = int(os.getenv("GAME_TARGET_FPS", str(self.display.target_fps)))
        self.display.simulation_tps = int(os.getenv("GAME_SIMULATION_TPS", str(self.display.simulation_tps)))
        self.display.fullscreen = os.getenv("GAME_FULLSCREEN", "false").lower() in ("true", "1", "yes")
        self.display.render_scale = float(os.getenv("GAME_RENDER_SCALE", str(self.display.render_scale)))

        # Audio
        self.audio.enabled = os.getenv("AUDIO_ENABLED", "true").lower() in ("true", "1", "yes")
        self.audio.master_volume = float(os.getenv("MASTER_VOLUME", str(self.audio.master_volume)))
        self.audio.music_volume = float(os.getenv("MUSIC_VOLUME", str(self.audio.music_volume)))
        self.audio.sfx_volume = float(os.getenv("SFX_VOLUME", str(self.audio.sfx_volume)))
        self.audio.ambience_volume = float(os.getenv("AMBIENCE_VOLUME", str(self.audio.ambience_volume)))

        # Debug
        self.debug.debug_mode = os.getenv("DEBUG_MODE", "false").lower() in ("true", "1", "yes")
        self.debug.log_level = os.getenv("LOG_LEVEL", self.debug.log_level).upper()
        self.debug.show_collision_boxes = os.getenv("SHOW_COLLISION_BOXES", "false").lower() in ("true", "1", "yes")
        self.debug.show_pathfinding_grid = os.getenv("SHOW_PATHFINDING_GRID", "false").lower() in ("true", "1", "yes")
        self.debug.show_ai_state_overlays = os.getenv("SHOW_AI_STATE_OVERLAYS", "false").lower() in ("true", "1", "yes")
        self.debug.show_fps_counter = os.getenv("SHOW_FPS_COUNTER", "true").lower() in ("true", "1", "yes")

        # Gameplay
        self.gameplay.difficulty_modifier = float(os.getenv("DIFFICULTY_MODIFIER", str(self.gameplay.difficulty_modifier)))
        self.gameplay.spawn_rate_multiplier = float(os.getenv("SPAWN_RATE_MULTIPLIER", str(self.gameplay.spawn_rate_multiplier)))
        self.gameplay.day_night_cycle_minutes = float(os.getenv("DAY_NIGHT_CYCLE_MINUTES", str(self.gameplay.day_night_cycle_minutes)))
        self.gameplay.autosave_interval_seconds = float(os.getenv("AUTOSAVE_INTERVAL_SECONDS", str(self.gameplay.autosave_interval_seconds)))
        self.gameplay.max_save_slots = int(os.getenv("MAX_SAVE_SLOTS", str(self.gameplay.max_save_slots)))
        self.gameplay.save_checksum_verification = os.getenv("SAVE_CHECKSUM_VERIFICATION", "true").lower() in ("true", "1", "yes")
        self.gameplay.save_directory = os.getenv("SAVE_DIRECTORY", self.gameplay.save_directory)

    def _load_json_file(self, path: Path) -> None:
        """Load overrides from JSON configuration file."""
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
                if "display" in data:
                    for k, v in data["display"].items():
                        if hasattr(self.display, k):
                            setattr(self.display, k, v)
                if "audio" in data:
                    for k, v in data["audio"].items():
                        if hasattr(self.audio, k):
                            setattr(self.audio, k, v)
                if "debug" in data:
                    for k, v in data["debug"].items():
                        if hasattr(self.debug, k):
                            setattr(self.debug, k, v)
                if "gameplay" in data:
                    for k, v in data["gameplay"].items():
                        if hasattr(self.gameplay, k):
                            setattr(self.gameplay, k, v)
        except Exception as e:
            raise ConfigError(f"Error parsing JSON config file {path}", {"error": str(e)})

    def validate(self) -> None:
        """Validate integrity and boundaries of all configuration parameters."""
        if self.display.window_width <= 320 or self.display.window_height <= 240:
            raise ConfigError("Window dimensions too small for game display.")
        if self.display.target_fps <= 0 or self.display.target_fps > 240:
            raise ConfigError(f"Invalid target FPS: {self.display.target_fps}")
        if self.display.simulation_tps <= 10 or self.display.simulation_tps > 120:
            raise ConfigError(f"Invalid simulation TPS: {self.display.simulation_tps}")
        if not (0.0 <= self.audio.master_volume <= 1.0):
            raise ConfigError("Master volume must be between 0.0 and 1.0")
        if not (0.0 <= self.audio.music_volume <= 1.0):
            raise ConfigError("Music volume must be between 0.0 and 1.0")
        if not (0.0 <= self.audio.sfx_volume <= 1.0):
            raise ConfigError("SFX volume must be between 0.0 and 1.0")
        if self.gameplay.difficulty_modifier <= 0:
            raise ConfigError("Difficulty modifier must be greater than zero.")
        if self.gameplay.max_save_slots <= 0:
            raise ConfigError("Max save slots must be at least 1.")

    def to_dict(self) -> Dict[str, Any]:
        """Convert entire config tree to nested dictionary."""
        return {
            "display": self.display.__dict__,
            "audio": self.audio.__dict__,
            "debug": self.debug.__dict__,
            "gameplay": self.gameplay.__dict__,
        }
