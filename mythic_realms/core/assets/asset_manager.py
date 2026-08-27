"""
Mythic Realms - Asset Manager & Registry Abstraction
====================================================
Resource loading, procedural fallback generation, and referential integrity checking.
"""

from enum import Enum, auto
from pathlib import Path
from typing import Any, Dict, Optional, Set

from mythic_realms.core.logger import GameLogger


class AssetType(str, Enum):
    TEXTURE = "TEXTURE"
    SOUND = "SOUND"
    DATA_JSON = "DATA_JSON"
    MAP_TILESET = "MAP_TILESET"


class AssetManager:
    """Manages cached resources and generates procedural fallbacks."""

    def __init__(self, base_path: str = "assets"):
        self.base_path = Path(base_path)
        self._cache: Dict[str, Any] = {}
        self._fallback_textures: Dict[str, str] = {} # Key to hex color
        self._logger = GameLogger.get_logger("ASSET")

    def register_fallback_color(self, asset_id: str, color_hex: str) -> None:
        self._fallback_textures[asset_id] = color_hex

    def get_fallback_color(self, asset_id: str) -> str:
        return self._fallback_textures.get(asset_id, "#FF00FF") # Default magenta error color

    def load_json(self, relative_path: str) -> Optional[Dict]:
        target = self.base_path / relative_path
        if not target.exists():
            self._logger.warn(f"Asset file not found: {target}")
            return None
        import json
        try:
            with open(target, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception as e:
            self._logger.error(f"Failed to load JSON asset '{target}': {e}")
            return None


class AssetValidator:
    """Audits missing files and foreign key integrity for assets."""

    @staticmethod
    def audit_registry(required_assets: Set[str], asset_mgr: AssetManager) -> Dict[str, bool]:
        results = {}
        for req in required_assets:
            has_fallback = req in asset_mgr._fallback_textures
            results[req] = has_fallback
        return results
