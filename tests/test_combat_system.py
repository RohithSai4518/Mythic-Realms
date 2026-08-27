"""
Automated Tests - Combat Formulas, Melee Arcs & Projectiles
===========================================================
"""

import pytest

from mythic_realms.combat.combat_manager import CombatManager
from mythic_realms.combat.damage import DamageInstance, DamageType
from mythic_realms.combat.formulas import CombatFormulas
from mythic_realms.entities.character import Character, Direction
from mythic_realms.entities.entity_manager import EntityManager
from mythic_realms.entities.stats import CharacterStats, StatType
from mythic_realms.math_2d.vector2 import Vector2
from mythic_realms.player.player import Player


class TestCombatFormulas:
    def test_armor_mitigation(self):
        # 100 damage against 100 armor -> 100 * (100/200) = 50 damage
        mitigated = CombatFormulas.calculate_mitigation(100.0, 100.0, penetration=0.0)
        assert mitigated == 50.0

    def test_elemental_resistance(self):
        # 100 fire damage against 50% resistance -> 50 damage
        dmg = CombatFormulas.calculate_elemental_damage(100.0, 0.50)
        assert dmg == 50.0


class TestCombatManager:
    def test_melee_attack_damages_enemy(self):
        em = EntityManager()
        combat = CombatManager(em)

        player = Player("Hero")
        player.transform.position = Vector2(100, 100)
        em.spawn(player)

        enemy = Character(name="Goblin")
        enemy.add_tag("enemy")
        enemy.transform.position = Vector2(120, 100) # In front of player
        player.facing = Direction.RIGHT
        em.spawn(enemy)
        em.update(0.016)

        initial_hp = enemy.stats.current_health
        success = combat.trigger_attack(player, "slash", target_pos=Vector2(120, 100))
        assert success

        combat.update(0.016)
        em.update(0.016)
        assert enemy.stats.current_health < initial_hp
