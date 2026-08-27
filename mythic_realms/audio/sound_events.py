"""
Mythic Realms - Audio Sound Event Definitions
=============================================
Sound triggers for combat, abilities, UI feedback, and ambient audio cues.
"""

from enum import Enum, auto


class SoundEvent(str, Enum):
    # Combat & Abilities
    SWORD_SWING = "SWORD_SWING"
    FIREBALL_CAST = "FIREBALL_CAST"
    FROST_NOVA = "FROST_NOVA"
    HIT_IMPACT = "HIT_IMPACT"
    CRITICAL_HIT = "CRITICAL_HIT"
    ENEMY_DEATH = "ENEMY_DEATH"
    BOSS_ROAR = "BOSS_ROAR"

    # Player Feedback
    LEVEL_UP = "LEVEL_UP"
    HEAL_POTION = "HEAL_POTION"
    DODGE_ROLL = "DODGE_ROLL"

    # UI & Interactions
    BUTTON_CLICK = "BUTTON_CLICK"
    CHEST_OPEN = "CHEST_OPEN"
    ITEM_PICKUP = "ITEM_PICKUP"
    QUEST_ACCEPTED = "QUEST_ACCEPTED"
    QUEST_COMPLETED = "QUEST_COMPLETED"
