"""
Mythic Realms - Character Class & Specialization Architecture
============================================================
Defines base class attributes, resource types (Mana, Rage, Energy),
scaling coefficients, innate perks, and class-specific abilities.
"""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Any, Dict, List, Optional

from mythic_realms.entities.stats import StatModifier, StatType


class ClassType(str, Enum):
    WARRIOR = "WARRIOR"
    PALADIN = "PALADIN"
    ROGUE = "ROGUE"
    MAGE = "MAGE"
    RANGER = "RANGER"


class ResourceType(str, Enum):
    MANA = "MANA"
    RAGE = "RAGE"
    ENERGY = "ENERGY"
    FOCUS = "FOCUS"


@dataclass
class ClassPerk:
    name: str
    description: str
    stat_modifiers: List[StatModifier] = field(default_factory=list)
    unlocked_at_level: int = 1


class CharacterClass(ABC):
    """Abstract base class for all player character class archetypes."""

    def __init__(self, class_type: ClassType, name: str, description: str):
        self.class_type = class_type
        self.name = name
        self.description = description
        self.primary_resource: ResourceType = ResourceType.MANA
        self.innate_perks: List[ClassPerk] = []
        self.stat_growth: Dict[StatType, float] = {}

    @abstractmethod
    def get_starting_abilities(self) -> List[str]:
        """Return IDs of initial abilities granted at Level 1."""
        pass

    @abstractmethod
    def get_scaling_multipliers(self) -> Dict[StatType, float]:
        """Return attribute scaling curves per level."""
        pass

    def get_perks_for_level(self, level: int) -> List[ClassPerk]:
        return [perk for perk in self.innate_perks if perk.unlocked_at_level <= level]
