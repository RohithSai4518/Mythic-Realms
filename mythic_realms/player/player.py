"""
Mythic Realms - Master Player Entity
====================================
Composes Player Character, Controller, Progression, Skill Tree,
and Active Effect containers into the primary player actor.
"""

from dataclasses import dataclass, field
from typing import Optional

from mythic_realms.entities.character import Character, CharacterActionState, Direction
from mythic_realms.player.active_effects import EffectContainer
from mythic_realms.player.controller import PlayerController
from mythic_realms.player.progression import PlayerProgression
from mythic_realms.player.skill_tree import SkillTreeManager


class Player(Character):
    """The central player hero actor."""
    def __init__(self, name: str = "Adventurer"):
        super().__init__(name=name)
        self.is_player = True
        self.add_tag("player")
        self.add_tag("friendly")

        # Subsystems
        self.progression = PlayerProgression(self.stats)
        self.skill_tree = SkillTreeManager(self.stats)
        self.effect_container = EffectContainer(self.stats)
        self.controller = PlayerController(self)

        # Hotbar abilities
        self.hotbar_slots = ["flame_burst", "whirlwind_cleave", "shadow_step", "frost_nova"]

    def update(self, dt: float) -> None:
        self.controller.update(dt)
        self.effect_container.update(dt)
        super().update(dt)

        # Freeze/stun override
        if self.effect_container.is_stunned_or_frozen:
            self.action_state = CharacterActionState.STUNNED
            self.transform.velocity = self.transform.velocity * 0.1
