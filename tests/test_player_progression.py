"""
Automated Tests - Player Progression, Skill Trees & Controller
==============================================================
"""

import pytest

from mythic_realms.entities.stats import CharacterStats, StatType
from mythic_realms.player.active_effects import ActiveEffect, EffectContainer, EffectType
from mythic_realms.player.player import Player
from mythic_realms.player.progression import PlayerProgression
from mythic_realms.player.skill_tree import SkillTreeManager


class TestProgression:
    def test_level_up_and_point_allocation(self):
        player = Player("Hero")
        needed = player.progression.xp_to_next_level
        levels_gained = player.progression.add_xp(needed)

        assert levels_gained == [2]
        assert player.progression.level == 2
        assert player.progression.unallocated_stat_points == 3
        assert player.progression.unallocated_skill_points == 1

        # Allocate stat point
        old_str = player.stats.get_stat(StatType.STRENGTH)
        ok = player.progression.allocate_stat_point(StatType.STRENGTH, 2)
        assert ok
        assert player.stats.base_stats[StatType.STRENGTH] == old_str + 2.0
        assert player.progression.unallocated_stat_points == 1


class TestSkillTree:
    def test_prerequisite_unlocks(self):
        player = Player("Hero")
        tree = player.skill_tree

        # Tier 2 cleave requires tier 1 heavy strike
        assert not tree.can_upgrade("warrior_cleave", available_points=5)

        # Unlock Tier 1 first
        points = tree.upgrade_skill("warrior_heavy_strike", available_points=5)
        assert points == 4

        # Now Tier 2 can be upgraded
        assert tree.can_upgrade("warrior_cleave", available_points=points)
        points = tree.upgrade_skill("warrior_cleave", available_points=points)
        assert points == 3


class TestActiveEffects:
    def test_burn_damage_over_time(self):
        stats = CharacterStats()
        container = EffectContainer(stats)

        burn = ActiveEffect(
            id="test_burn",
            name="Burn",
            effect_type=EffectType.BURN,
            duration=3.0,
            max_duration=3.0,
            tick_interval=1.0,
            tick_value=10.0
        )
        container.apply_effect(burn)
        initial_hp = stats.current_health

        # Tick 1.05s -> triggers 1 burn tick
        container.update(1.05)
        assert stats.current_health < initial_hp
