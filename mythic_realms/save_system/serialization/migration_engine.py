"""
Mythic Realms - Save Version Migration Engine
=============================================
Upgrades legacy save payloads across version schema updates seamlessly.
"""

from typing import Any, Callable, Dict, List, Tuple


class SaveMigrationEngine:
    _migration_steps: Dict[Tuple[int, int], Callable[[Dict[str, Any]], Dict[str, Any]]] = {}

    @classmethod
    def register_migration(cls, from_version: int, to_version: int, fn: Callable[[Dict[str, Any]], Dict[str, Any]]) -> None:
        cls._migration_steps[(from_version, to_version)] = fn

    @classmethod
    def migrate(cls, payload: Dict[str, Any], current_version: int, target_version: int) -> Dict[str, Any]:
        v = current_version
        while v < target_version:
            next_v = v + 1
            key = (v, next_v)
            if key in cls._migration_steps:
                payload = cls._migration_steps[key](payload)
                payload["save_version"] = next_v
                v = next_v
            else:
                payload["save_version"] = next_v
                v = next_v
        return payload
