"""
Mythic Realms - Base Enemy Entity
=================================
Living adversary entity with tier classification (Common, Elite, MiniBoss, MajorBoss),
experience and currency rewards, loot table bindings, and AI brain integration.
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Optional

from mythic_realms.ai.ai_controller import AIArchetype, AIController
from mythic_realms.combat.combat_manager import CombatManager
from mythic_realms.entities.character import Character
from mythic_realms.entities.stats import CharacterStats, StatType


class EnemyTier(str, Enum):
    MINION = "MINION"
    COMMON = "COMMON"
    ELITE = "ELITE"
    MINIBOSS = "MINIBOSS"
    MAJOR_BOSS = "MAJOR_BOSS"


@dataclass(eq=False)
class Enemy(Character):
    tier: EnemyTier = EnemyTier.COMMON
    xp_reward: int = 25
    gold_reward_min: int = 2
    gold_reward_max: int = 8
    loot_table_id: str = "common_drops"
    ai_controller: Optional[AIController] = None

    def __post_init__(self):
        self.add_tag("enemy")
        self.add_tag(f"tier_{self.tier.value.lower()}")

    def setup_ai(self, combat_manager: CombatManager, archetype: AIArchetype = AIArchetype.MELEE_AGGRESSIVE) -> None:
        self.ai_controller = AIController(self, archetype=archetype, combat_manager=combat_manager)

    def update(self, dt: float) -> None:
        super().update(dt)
        if self.ai_controller and self.is_alive:
            self.ai_controller.update(dt)
