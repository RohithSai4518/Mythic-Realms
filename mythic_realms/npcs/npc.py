"""
Mythic Realms - Base Non-Player Character (NPC)
===============================================
Friendly and neutral townfolk, quest givers, and shopkeepers.
"""

from dataclasses import dataclass, field
from typing import Optional

from mythic_realms.entities.character import Character
from mythic_realms.npcs.reputation import Faction
from mythic_realms.npcs.schedule import NPCSchedule


@dataclass(eq=False)
class NPC(Character):
    occupation: str = "Villager"
    faction: Faction = Faction.VALE_SETTLERS
    dialogue_tree_id: Optional[str] = None
    merchant_id: Optional[str] = None
    schedule: Optional[NPCSchedule] = None
    interaction_radius: float = 48.0

    def __post_init__(self):
        self.add_tag("npc")
        self.add_tag("friendly")

    def can_talk_to(self, player_character: Character) -> bool:
        dist = (player_character.transform.position - self.transform.position).length()
        return dist <= self.interaction_radius
