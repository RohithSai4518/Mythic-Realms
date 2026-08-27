"""
Automated Unit Tests - World Puzzles, Quests, Sockets & Analytics
"""

import pytest
from mythic_realms.world.puzzles.switch_puzzle import SequentialSwitchPuzzle
from mythic_realms.world.discovery.fog_of_war import FogOfWarTracker, PointOfInterest
from mythic_realms.world.fast_travel.waystone_network import WaystoneNetwork
from mythic_realms.npcs.npc_database import NPCDatabase
from mythic_realms.quests.chains.main_story_chain import MainStoryQuests
from mythic_realms.analytics.achievement_definitions import AchievementTracker
from mythic_realms.analytics.lifetime_stats import LifetimeStats
from mythic_realms.math_2d.vector2 import Vector2


def test_sequential_switch_puzzle():
    puzzle = SequentialSwitchPuzzle("vault_puzzle", ["switch_red", "switch_blue", "switch_gold"])
    assert not puzzle.is_solved

    # Wrong order
    assert not puzzle.activate_switch("switch_gold")
    assert len(puzzle.current_input) == 0

    # Correct sequence
    assert puzzle.activate_switch("switch_red")
    assert puzzle.activate_switch("switch_blue")
    assert puzzle.activate_switch("switch_gold")
    assert puzzle.is_solved


def test_fog_of_war_and_poi():
    fog = FogOfWarTracker(50, 50, sector_size=5)
    poi = PointOfInterest("poi_cave", "Hidden Crystal Cave", Vector2(100, 100))
    fog.add_poi(poi)

    assert fog.exploration_percentage == 0.0
    discovered = fog.reveal_area(Vector2(100, 100))
    assert len(discovered) == 1
    assert "Hidden Crystal Cave" in discovered
    assert poi.is_discovered
    assert fog.exploration_percentage > 0.0


def test_npc_database_and_quests():
    npcs = NPCDatabase.get_all_npcs()
    assert len(npcs) >= 20

    cedric = NPCDatabase.get_npc("npc_elder_cedric")
    assert cedric is not None
    assert cedric.name == "Elder Cedric"

    main_quests = MainStoryQuests.get_all_main_quests()
    assert len(main_quests) >= 8


def test_achievements_and_stats():
    tracker = AchievementTracker()
    assert tracker.unlocked_count == 0

    # Progress combat achievement
    unlocked = tracker.record_event("ach_first_blood", 1)
    assert unlocked is not None
    assert unlocked.is_unlocked
    assert tracker.unlocked_count == 1

    stats = LifetimeStats()
    stats.total_enemies_defeated += 12
    stats.total_gold_earned += 350
    summary = stats.to_formatted_summary()
    assert summary["Enemies Defeated"] == "12"
    assert summary["Gold Earned"] == "350g"
