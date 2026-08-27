"""
Mythic Realms - Fire Elemental Familiar Companion AI & Progression
"""

from dataclasses import dataclass
from typing import Dict, List, Optional
from mythic_realms.entities.character import Character
from mythic_realms.math_2d.vector2 import Vector2


class ElementalCompanion(Character):
    """AI Controlled companion creature: Fire Elemental Familiar."""
    def __init__(self, owner_id: str, level: int = 1):
        super().__init__(name="Fire Elemental Familiar")
        self.owner_id = owner_id
        self.level = level
        self.follow_distance = 60.0
        self.attack_range = 40.0

    def execute_companion_skill_01(self, target: Character) -> float:
        """Executes special companion ability #1."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 1 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg

    def execute_companion_skill_02(self, target: Character) -> float:
        """Executes special companion ability #2."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 2 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg

    def execute_companion_skill_03(self, target: Character) -> float:
        """Executes special companion ability #3."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 3 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg

    def execute_companion_skill_04(self, target: Character) -> float:
        """Executes special companion ability #4."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 4 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg

    def execute_companion_skill_05(self, target: Character) -> float:
        """Executes special companion ability #5."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 5 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg

    def execute_companion_skill_06(self, target: Character) -> float:
        """Executes special companion ability #6."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 6 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg

    def execute_companion_skill_07(self, target: Character) -> float:
        """Executes special companion ability #7."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 7 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg

    def execute_companion_skill_08(self, target: Character) -> float:
        """Executes special companion ability #8."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 8 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg

    def execute_companion_skill_09(self, target: Character) -> float:
        """Executes special companion ability #9."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 9 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg

    def execute_companion_skill_10(self, target: Character) -> float:
        """Executes special companion ability #10."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 10 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg

    def execute_companion_skill_11(self, target: Character) -> float:
        """Executes special companion ability #11."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 11 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg

    def execute_companion_skill_12(self, target: Character) -> float:
        """Executes special companion ability #12."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 12 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg

    def execute_companion_skill_13(self, target: Character) -> float:
        """Executes special companion ability #13."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 13 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg

    def execute_companion_skill_14(self, target: Character) -> float:
        """Executes special companion ability #14."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 14 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg

    def execute_companion_skill_15(self, target: Character) -> float:
        """Executes special companion ability #15."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 15 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg

    def execute_companion_skill_16(self, target: Character) -> float:
        """Executes special companion ability #16."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 16 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg

    def execute_companion_skill_17(self, target: Character) -> float:
        """Executes special companion ability #17."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 17 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg

    def execute_companion_skill_18(self, target: Character) -> float:
        """Executes special companion ability #18."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 18 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg

    def execute_companion_skill_19(self, target: Character) -> float:
        """Executes special companion ability #19."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 19 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg

    def execute_companion_skill_20(self, target: Character) -> float:
        """Executes special companion ability #20."""
        if not target.is_alive:
            return 0.0
        dmg = (15.0 + 20 * 3.5) * (1.0 + self.level * 0.08)
        target.stats.take_damage(dmg)
        return dmg
