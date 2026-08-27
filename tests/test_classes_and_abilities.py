"""
Automated Unit Tests - Classes, Abilities & Combat Mechanics
"""

import pytest
from mythic_realms.player.classes.warrior import WarriorClass, MageClass, RogueClass
from mythic_realms.player.abilities.ability_registry import AbilityRegistry, AbilityInstance
from mythic_realms.combat.state_machine.combat_fsm import CombatStateMachine, CombatActionState
from mythic_realms.combat.combos.combo_tracker import ComboTracker
from mythic_realms.combat.defense.block_parry import BlockParrySystem, DefenseResult, PoiseSystem
from mythic_realms.combat.damage import DamageInstance, DamageType
from mythic_realms.entities.character import Character


def test_character_class_perks():
    warrior = WarriorClass()
    assert warrior.name == "Warrior"
    assert len(warrior.get_starting_abilities()) >= 3
    perks = warrior.get_perks_for_level(1)
    assert len(perks) >= 1
    assert perks[0].name == "Thick Hide"


def test_ability_registry_and_cooldown():
    profile = AbilityRegistry.get("slash")
    assert profile is not None
    assert profile.name == "Blade Slash"

    instance = AbilityInstance(profile)
    assert instance.is_ready

    # Mock caster
    caster = Character(name="Hero")
    assert instance.trigger(caster)
    assert not instance.is_ready
    assert instance.current_cooldown > 0.0

    # Advance cooldown
    instance.update(profile.cooldown + 0.1)
    assert instance.is_ready


def test_combat_fsm_and_combos():
    fsm = CombatStateMachine()
    assert fsm.state == CombatActionState.IDLE
    assert fsm.can_attack

    # Trigger attack
    assert fsm.trigger_attack("slash", windup=0.1, active=0.1, recovery=0.1)
    assert fsm.state == CombatActionState.WINDUP

    fsm.update(0.11)
    assert fsm.state == CombatActionState.ACTIVE

    fsm.update(0.11)
    assert fsm.state == CombatActionState.RECOVERY

    fsm.update(0.11)
    assert fsm.state == CombatActionState.IDLE

    # Combo tracker
    tracker = ComboTracker(reset_timeout=1.0)
    assert tracker.combo_count == 0
    tracker.record_hit("slash_1")
    tracker.record_hit("slash_2")
    tracker.record_hit("slash_3")
    assert tracker.combo_count == 3
    assert tracker.is_finisher_ready()
    assert tracker.current_multiplier > 1.0


def test_poise_break_and_parry():
    poise = PoiseSystem(max_poise=100.0)
    assert not poise.apply_poise_damage(40.0)
    assert poise.current_poise == 60.0

    # Apply remaining poise damage to break
    assert poise.apply_poise_damage(70.0) # Break!
    assert poise.current_poise == 100.0 # Reset
