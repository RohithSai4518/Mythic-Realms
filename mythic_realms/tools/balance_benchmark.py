"""
Mythic Realms - Headless 10,000-Tick Combat & Progression Benchmark
===================================================================
Simulates thousands of combat rounds, hero leveling, damage scaling,
and economy transactions without graphics rendering to stress test math models.
"""

import time
from typing import Dict

from mythic_realms.combat.damage import DamageInstance, DamageType
from mythic_realms.combat.formulas import CombatFormulas
from mythic_realms.entities.character import Character
from mythic_realms.entities.stats import CharacterStats, StatType
from mythic_realms.player.classes.warrior import MageClass, WarriorClass


class BalanceBenchmark:
    @staticmethod
    def run_benchmark(total_ticks: int = 10000) -> Dict[str, float]:
        start = time.perf_counter()

        hero = Character(name="SimulatedHero")
        hero.stats = CharacterStats()
        hero.stats.base_stats[StatType.PHYSICAL_ATTACK] = 50.0
        hero.stats.base_stats[StatType.PHYSICAL_DEFENSE] = 20.0
        hero.stats.base_stats[StatType.MAX_HEALTH] = 500.0
        hero.stats.current_health = 500.0

        enemy = Character(name="SimulatedBehemoth")
        enemy.stats = CharacterStats()
        enemy.stats.base_stats[StatType.PHYSICAL_ATTACK] = 30.0
        enemy.stats.base_stats[StatType.PHYSICAL_DEFENSE] = 15.0
        enemy.stats.base_stats[StatType.MAX_HEALTH] = 10000.0
        enemy.stats.current_health = 10000.0

        total_damage_dealt = 0.0
        crits_landed = 0

        for tick in range(total_ticks):
            # Compute attack damage
            dmg_inst = DamageInstance(base_amount=25.0, damage_type=DamageType.PHYSICAL, attacker_id="hero")
            dmg, is_crit = CombatFormulas.resolve_damage(
                dmg_instance=dmg_inst,
                target_stats=enemy.stats
            )
            total_damage_dealt += dmg
            if is_crit:
                crits_landed += 1

            # Enemy counter-attack
            counter_inst = DamageInstance(base_amount=15.0, damage_type=DamageType.PHYSICAL, attacker_id="enemy")
            counter, _ = CombatFormulas.resolve_damage(
                dmg_instance=counter_inst,
                target_stats=hero.stats
            )

        elapsed = time.perf_counter() - start
        tps = total_ticks / max(0.0001, elapsed)

        return {
            "ticks": total_ticks,
            "elapsed_seconds": round(elapsed, 4),
            "ticks_per_second": round(tps, 1),
            "total_damage_simulated": round(total_damage_dealt, 1),
            "crits_percentage": round((crits_landed / total_ticks) * 100.0, 2)
        }


if __name__ == "__main__":
    results = BalanceBenchmark.run_benchmark(10000)
    print("=" * 60)
    print("         HEADLESS 10,000-TICK BALANCE BENCHMARK")
    print("=" * 60)
    for k, v in results.items():
        print(f" • {k:<25}: {v}")
    print("=" * 60)
