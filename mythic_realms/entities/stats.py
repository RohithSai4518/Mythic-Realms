"""
Mythic Realms - RPG Attribute & Statistics System
=================================================
Deep layered statistics model computing effective stats dynamically from:
Base Attributes + Equipment Modifiers + Active Buffs/Debuffs + Talent Perks.
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Dict, List, Optional


class StatType(str, Enum):
    # Core Vitality Pools
    MAX_HEALTH = "MAX_HEALTH"
    MAX_STAMINA = "MAX_STAMINA"
    MAX_MANA = "MAX_MANA"

    # Core Attributes
    STRENGTH = "STRENGTH"
    AGILITY = "AGILITY"
    ARCANA = "ARCANA"
    ENDURANCE = "ENDURANCE"

    # Combat Ratings
    PHYSICAL_ATTACK = "PHYSICAL_ATTACK"
    MAGIC_ATTACK = "MAGIC_ATTACK"
    PHYSICAL_DEFENSE = "PHYSICAL_DEFENSE"
    MAGIC_DEFENSE = "MAGIC_DEFENSE"
    CRITICAL_CHANCE = "CRITICAL_CHANCE"     # 0.05 = 5%
    CRITICAL_MULTIPLIER = "CRITICAL_MULTIPLIER" # 1.5 = 150%
    MOVE_SPEED = "MOVE_SPEED"               # Pixels per second
    ATTACK_SPEED = "ATTACK_SPEED"           # Attacks per second multiplier
    COOLDOWN_REDUCTION = "COOLDOWN_REDUCTION" # 0.0 to 0.5 (50% max)

    # Resistances (0.0 to 0.8 max)
    RESIST_FIRE = "RESIST_FIRE"
    RESIST_FROST = "RESIST_FROST"
    RESIST_SHOCK = "RESIST_SHOCK"
    RESIST_POISON = "RESIST_POISON"
    RESIST_ARCANE = "RESIST_ARCANE"


@dataclass
class StatModifier:
    source: str
    stat_type: StatType
    flat_bonus: float = 0.0
    percent_multiplier: float = 0.0  # 0.10 = +10%
    duration: Optional[float] = None  # None = permanent (e.g. gear)

    def is_expired(self) -> bool:
        if self.duration is None:
            return False
        return self.duration <= 0.0


@dataclass
class CharacterStats:
    # Current vital resource pools
    current_health: float = 100.0
    current_stamina: float = 100.0
    current_mana: float = 50.0

    # Regeneration rates per second
    health_regen_rate: float = 0.5
    stamina_regen_rate: float = 15.0
    mana_regen_rate: float = 2.0

    # Base stat values
    base_stats: Dict[StatType, float] = field(default_factory=lambda: {
        StatType.MAX_HEALTH: 100.0,
        StatType.MAX_STAMINA: 100.0,
        StatType.MAX_MANA: 50.0,
        StatType.STRENGTH: 10.0,
        StatType.AGILITY: 10.0,
        StatType.ARCANA: 10.0,
        StatType.ENDURANCE: 10.0,
        StatType.PHYSICAL_ATTACK: 15.0,
        StatType.MAGIC_ATTACK: 10.0,
        StatType.PHYSICAL_DEFENSE: 5.0,
        StatType.MAGIC_DEFENSE: 5.0,
        StatType.CRITICAL_CHANCE: 0.05,
        StatType.CRITICAL_MULTIPLIER: 1.5,
        StatType.MOVE_SPEED: 180.0,
        StatType.ATTACK_SPEED: 1.0,
        StatType.COOLDOWN_REDUCTION: 0.0,
        StatType.RESIST_FIRE: 0.0,
        StatType.RESIST_FROST: 0.0,
        StatType.RESIST_SHOCK: 0.0,
        StatType.RESIST_POISON: 0.0,
        StatType.RESIST_ARCANE: 0.0,
    })

    # Active modifiers (gear, buffs, debuffs, potions)
    modifiers: List[StatModifier] = field(default_factory=list)

    def get_stat(self, stat_type: StatType) -> float:
        """Compute the effective stat value factoring in flat additions and percentage multipliers."""
        base = self.base_stats.get(stat_type, 0.0)

        # Attribute derivations
        if stat_type == StatType.MAX_HEALTH:
            base += self.get_stat(StatType.ENDURANCE) * 10.0
        elif stat_type == StatType.MAX_STAMINA:
            base += self.get_stat(StatType.ENDURANCE) * 5.0
        elif stat_type == StatType.MAX_MANA:
            base += self.get_stat(StatType.ARCANA) * 10.0
        elif stat_type == StatType.PHYSICAL_ATTACK:
            base += self.get_stat(StatType.STRENGTH) * 2.0
        elif stat_type == StatType.MAGIC_ATTACK:
            base += self.get_stat(StatType.ARCANA) * 2.5
        elif stat_type == StatType.CRITICAL_CHANCE:
            base += self.get_stat(StatType.AGILITY) * 0.002
        elif stat_type == StatType.PHYSICAL_DEFENSE:
            base += self.get_stat(StatType.ENDURANCE) * 0.8

        flat_sum = sum(m.flat_bonus for m in self.modifiers if m.stat_type == stat_type and not m.is_expired())
        pct_sum = sum(m.percent_multiplier for m in self.modifiers if m.stat_type == stat_type and not m.is_expired())

        effective = (base + flat_sum) * (1.0 + pct_sum)

        # Caps and Bounds
        if stat_type == StatType.CRITICAL_CHANCE:
            effective = max(0.0, min(0.85, effective))  # 85% crit cap
        elif stat_type == StatType.COOLDOWN_REDUCTION:
            effective = max(0.0, min(0.50, effective))  # 50% CDR cap
        elif "RESIST" in stat_type.value:
            effective = max(-0.5, min(0.80, effective)) # 80% resist cap

        return max(0.0, effective)

    def add_modifier(self, modifier: StatModifier) -> None:
        self.modifiers.append(modifier)

    def remove_modifiers_from_source(self, source: str) -> int:
        initial = len(self.modifiers)
        self.modifiers = [m for m in self.modifiers if m.source != source]
        return initial - len(self.modifiers)

    def update(self, dt: float) -> None:
        """Update active modifier durations and regenerate health/stamina/mana."""
        # Update and prune temporary modifiers
        for m in self.modifiers:
            if m.duration is not None:
                m.duration -= dt
        self.modifiers = [m for m in self.modifiers if not m.is_expired()]

        # Regenerate pools
        max_hp = self.get_stat(StatType.MAX_HEALTH)
        max_stm = self.get_stat(StatType.MAX_STAMINA)
        max_mp = self.get_stat(StatType.MAX_MANA)

        if self.current_health < max_hp and self.current_health > 0:
            self.current_health = min(max_hp, self.current_health + self.health_regen_rate * dt)

        if self.current_stamina < max_stm:
            self.current_stamina = min(max_stm, self.current_stamina + self.stamina_regen_rate * dt)

        if self.current_mana < max_mp:
            self.current_mana = min(max_mp, self.current_mana + self.mana_regen_rate * dt)

    def take_damage(self, amount: float) -> float:
        """Subtract damage from current HP. Returns actual damage taken."""
        actual = min(self.current_health, max(0.0, amount))
        self.current_health = max(0.0, self.current_health - actual)
        return actual

    def heal(self, amount: float) -> float:
        """Add healing to current HP. Returns actual amount healed."""
        max_hp = self.get_stat(StatType.MAX_HEALTH)
        room = max(0.0, max_hp - self.current_health)
        actual = min(room, max(0.0, amount))
        self.current_health += actual
        return actual

    def consume_stamina(self, amount: float) -> bool:
        if self.current_stamina >= amount:
            self.current_stamina -= amount
            return True
        return False

    def consume_mana(self, amount: float) -> bool:
        if self.current_mana >= amount:
            self.current_mana -= amount
            return True
        return False

    @property
    def is_alive(self) -> bool:
        return self.current_health > 0.0
