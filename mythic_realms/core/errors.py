"""
Mythic Realms - Core Exception & Error Handling Hierarchy
=========================================================
Defines domain-specific exceptions used across all 18 subsystems
to ensure graceful error recovery, structured diagnostics, and
safe failure states without game crashes.
"""

from typing import Any, Optional, Dict


class MythicRealmsError(Exception):
    """Base exception for all Mythic Realms game engine errors."""
    def __init__(self, message: str, details: Optional[Dict[str, Any]] = None):
        super().__init__(message)
        self.message = message
        self.details = details or {}

    def __str__(self) -> str:
        if self.details:
            return f"{self.message} | Details: {self.details}"
        return self.message


class ConfigError(MythicRealmsError):
    """Raised when configuration values are missing, invalid, or corrupted."""
    pass


class EngineError(MythicRealmsError):
    """Raised during engine initialization, lifecycle, or subsystem failures."""
    pass


class StateError(MythicRealmsError):
    """Raised when an invalid state transition or unhandled state is encountered."""
    pass


class EntityError(MythicRealmsError):
    """Raised for entity lifecycle, component missing, or ID collision errors."""
    pass


class Math2DError(MythicRealmsError):
    """Raised for geometry calculation errors such as zero-division in normalization."""
    pass


class CombatError(MythicRealmsError):
    """Raised for invalid combat resolutions, missing targets, or formula errors."""
    pass


class AIError(MythicRealmsError):
    """Raised when an AI behavior tree or state evaluation fails unexpectedly."""
    pass


class WorldError(MythicRealmsError):
    """Raised for invalid tilemap coordinates, missing regions, or map generator failures."""
    pass


class QuestError(MythicRealmsError):
    """Raised when quest prerequisites, objectives, or stage transitions are malformed."""
    pass


class DialogueError(MythicRealmsError):
    """Raised when dialogue graphs contain missing nodes, circular deadlocks, or bad actions."""
    pass


class InventoryError(MythicRealmsError):
    """Raised when inventory operations (add, remove, equip, stack) violate capacity or slot rules."""
    pass


class CraftingError(MythicRealmsError):
    """Raised when crafting recipes lack materials, station requirements, or valid outputs."""
    pass


class EconomyError(MythicRealmsError):
    """Raised when transactions fail due to insufficient funds, bad merchants, or pricing faults."""
    pass


class SaveLoadError(MythicRealmsError):
    """Raised when save files are missing, corrupted, checksum invalid, or version incompatible."""
    pass


class AudioError(MythicRealmsError):
    """Raised when audio playback, channel management, or sound generation fails."""
    pass


class UIError(MythicRealmsError):
    """Raised when UI component layout, rendering, or event propagation encounters an error."""
    pass
