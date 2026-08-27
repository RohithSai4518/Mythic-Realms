"""
Mythic Realms - Active Status Effects & Buff/Debuff System
==========================================================
Manages periodic damage over time (Burn, Poison, Bleed), crowd control
(Stun, Freeze, Root), stat enhancements (Empower, Haste), and stack counts.
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Callable, Dict, List, Optional

from mythic_realms.entities.stats import CharacterStats, StatModifier, StatType


class EffectType(str, Enum):
    # Damage over time (DOT)
    BURN = "BURN"
    POISON = "POISON"
    BLEED = "BLEED"

    # Crowd Control (CC)
    FREEZE = "FREEZE"
    STUN = "STUN"
    ROOT = "ROOT"
    SLOW = "SLOW"

    # Buffs
    REGENERATION = "REGENERATION"
    EMPOWER = "EMPOWER"
    HASTE = "HASTE"
    ARCANE_BARRIER = "ARCANE_BARRIER"


@dataclass
class ActiveEffect:
    id: str
    name: str
    effect_type: EffectType
    duration: float
    max_duration: float
    tick_interval: float = 1.0
    tick_timer: float = 0.0
    tick_value: float = 0.0  # Damage or healing per tick
    stacks: int = 1
    max_stacks: int = 5
    stat_modifiers: List[StatModifier] = field(default_factory=list)
    source_id: Optional[str] = None

    @property
    def is_expired(self) -> bool:
        return self.duration <= 0.0


class EffectContainer:
    """Manages active status effects on an entity, handling ticks and stat updates."""
    def __init__(self, stats: CharacterStats):
        self.stats = stats
        self.effects: Dict[str, ActiveEffect] = {}
        self.on_tick_damage: Optional[Callable[[str, float, EffectType], None]] = None

    def apply_effect(self, effect: ActiveEffect) -> None:
        """Add or stack a status effect."""
        if effect.id in self.effects:
            existing = self.effects[effect.id]
            existing.duration = min(existing.max_duration, existing.duration + effect.duration)
            if existing.stacks < existing.max_stacks:
                existing.stacks += 1
                existing.tick_value += effect.tick_value * 0.5
        else:
            self.effects[effect.id] = effect
            for mod in effect.stat_modifiers:
                self.stats.add_modifier(mod)

    def remove_effect(self, effect_id: str) -> None:
        if effect_id in self.effects:
            effect = self.effects[effect_id]
            self.stats.remove_modifiers_from_source(f"effect_{effect.id}")
            del self.effects[effect_id]

    def has_effect_type(self, effect_type: EffectType) -> bool:
        return any(e.effect_type == effect_type for e in self.effects.values())

    @property
    def is_stunned_or_frozen(self) -> bool:
        return self.has_effect_type(EffectType.STUN) or self.has_effect_type(EffectType.FREEZE)

    def update(self, dt: float) -> None:
        """Advance durations and trigger interval ticks."""
        expired_ids = []

        for effect_id, effect in self.effects.items():
            effect.duration -= dt
            effect.tick_timer += dt

            # Check periodic interval ticks
            if effect.tick_timer >= effect.tick_interval:
                effect.tick_timer -= effect.tick_interval
                self._process_tick(effect)

            if effect.is_expired:
                expired_ids.append(effect_id)

        for eid in expired_ids:
            self.remove_effect(eid)

    def _process_tick(self, effect: ActiveEffect) -> None:
        """Execute tick payload based on effect category."""
        if effect.effect_type in (EffectType.BURN, EffectType.POISON, EffectType.BLEED):
            # Resistances check
            dmg = effect.tick_value * effect.stacks
            if effect.effect_type == EffectType.BURN:
                dmg *= (1.0 - self.stats.get_stat(StatType.RESIST_FIRE))
            elif effect.effect_type == EffectType.POISON:
                dmg *= (1.0 - self.stats.get_stat(StatType.RESIST_POISON))

            actual_dmg = self.stats.take_damage(dmg)
            if self.on_tick_damage:
                self.on_tick_damage(effect.source_id or "world", actual_dmg, effect.effect_type)

        elif effect.effect_type == EffectType.REGENERATION:
            self.stats.heal(effect.tick_value * effect.stacks)

    def clear(self) -> None:
        for eid in list(self.effects.keys()):
            self.remove_effect(eid)
