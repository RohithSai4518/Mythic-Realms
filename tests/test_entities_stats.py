"""
Automated Tests - Entities, Stats & Modifiers
=============================================
"""

import pytest

from mythic_realms.entities.character import Character, CharacterActionState, Direction
from mythic_realms.entities.entity import Entity
from mythic_realms.entities.entity_manager import EntityManager
from mythic_realms.entities.stats import CharacterStats, StatModifier, StatType
from mythic_realms.math_2d.vector2 import Vector2


class TestStats:
    def test_stat_derivations(self):
        stats = CharacterStats()
        base_hp = stats.get_stat(StatType.MAX_HEALTH)
        stats.base_stats[StatType.ENDURANCE] += 10.0
        # +10 Endurance gives +100 HP
        assert stats.get_stat(StatType.MAX_HEALTH) == base_hp + 100.0

    def test_stat_modifiers_and_expiration(self):
        stats = CharacterStats()
        base_atk = stats.get_stat(StatType.PHYSICAL_ATTACK)

        # Add temporary buff
        mod = StatModifier(source="buff", stat_type=StatType.PHYSICAL_ATTACK, flat_bonus=15.0, duration=2.0)
        stats.add_modifier(mod)
        assert stats.get_stat(StatType.PHYSICAL_ATTACK) == base_atk + 15.0

        # Tick 2.5 seconds -> buff should expire
        stats.update(2.5)
        assert stats.get_stat(StatType.PHYSICAL_ATTACK) == base_atk


class TestEntityManager:
    def test_spawn_and_query(self):
        em = EntityManager()
        e1 = Entity(name="E1")
        e1.add_tag("ally")
        e1.transform.position = Vector2(10, 10)

        e2 = Entity(name="E2")
        e2.add_tag("enemy")
        e2.transform.position = Vector2(500, 500)

        em.spawn(e1)
        em.spawn(e2)
        em.update(0.016)

        assert len(em) == 2
        allies = em.get_by_tag("ally")
        assert len(allies) == 1
        assert allies[0].name == "E1"

        rad_hits = em.query_radius(Vector2(10, 10), 30.0)
        assert len(rad_hits) == 1
        assert rad_hits[0].id == e1.id
