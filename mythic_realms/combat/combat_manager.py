"""
Mythic Realms - Master Combat Manager & Collision Arbiter
=========================================================
Executes melee sweeps, projectile launches, hitbox intersection queries,
damage calculations, knockback physics, and dispatches combat events.
"""

from dataclasses import dataclass, field
import math
import random
from typing import Callable, Dict, List, Optional

from mythic_realms.combat.attacks import AttackProfile, AttackRegistry, AttackShape
from mythic_realms.combat.damage import DamageInstance, DamageType
from mythic_realms.combat.formulas import CombatFormulas
from mythic_realms.combat.projectiles import Projectile
from mythic_realms.core.events import CombatDamageEvent, EntityDiedEvent, EventBus
from mythic_realms.core.logger import LogChannel, log_debug, log_info
from mythic_realms.entities.character import Character, CharacterActionState, Direction
from mythic_realms.entities.entity import Entity
from mythic_realms.entities.entity_manager import EntityManager
from mythic_realms.entities.stats import CharacterStats, StatType
from mythic_realms.math_2d.circle import Circle
from mythic_realms.math_2d.vector2 import Vector2


@dataclass
class FloatingCombatText:
    text: str
    position: Vector2
    color: str
    lifetime: float = 0.8
    velocity: Vector2 = field(default_factory=lambda: Vector2(0.0, -40.0))


class CombatManager:
    """Central manager processing attacks, damage resolution, and active projectiles."""
    def __init__(self, entity_manager: EntityManager):
        self.entity_manager = entity_manager
        self.projectiles: List[Projectile] = []
        self.floating_texts: List[FloatingCombatText] = []
        self.event_bus = EventBus.get_instance()
        self.cooldowns: Dict[str, Dict[str, float]] = {}  # entity_id -> { attack_id -> remaining }

    def is_ability_ready(self, entity_id: str, attack_id: str) -> bool:
        if entity_id not in self.cooldowns:
            return True
        return self.cooldowns[entity_id].get(attack_id, 0.0) <= 0.0

    def get_remaining_cooldown(self, entity_id: str, attack_id: str) -> float:
        if entity_id not in self.cooldowns:
            return 0.0
        return max(0.0, self.cooldowns[entity_id].get(attack_id, 0.0))

    def trigger_attack(
        self,
        attacker: Character,
        attack_id: str,
        target_pos: Optional[Vector2] = None
    ) -> bool:
        """Attempt to execute an attack profile from an attacker."""
        profile = AttackRegistry.get(attack_id)
        if not profile or not attacker.can_act:
            return False

        # Cooldown check
        if not self.is_ability_ready(attacker.id, attack_id):
            return False

        # Resource costs
        stats = attacker.stats
        if profile.stamina_cost > 0 and not stats.consume_stamina(profile.stamina_cost):
            return False
        if profile.mana_cost > 0 and not stats.consume_mana(profile.mana_cost):
            return False

        # Apply cooldown (factoring in Cooldown Reduction stat)
        cdr = stats.get_stat(StatType.COOLDOWN_REDUCTION)
        actual_cd = profile.cooldown * (1.0 - cdr)
        if attacker.id not in self.cooldowns:
            self.cooldowns[attacker.id] = {}
        self.cooldowns[attacker.id][attack_id] = actual_cd

        # Set character animation state
        attacker.action_state = CharacterActionState.ATTACKING
        attacker.action_timer = profile.recovery_time

        # Target direction
        origin = attacker.transform.position
        if target_pos is not None:
            direction = (target_pos - origin).normalized()
        else:
            facing_map = {
                Direction.UP: Vector2.up(),
                Direction.DOWN: Vector2.down(),
                Direction.LEFT: Vector2.left(),
                Direction.RIGHT: Vector2.right(),
            }
            direction = facing_map.get(attacker.facing, Vector2.down())

        # Determine attack scaling stat
        if profile.damage_type == DamageType.PHYSICAL:
            stat_bonus = stats.get_stat(StatType.PHYSICAL_ATTACK)
        else:
            stat_bonus = stats.get_stat(StatType.MAGIC_ATTACK)

        crit_chance = stats.get_stat(StatType.CRITICAL_CHANCE)
        crit_mult = stats.get_stat(StatType.CRITICAL_MULTIPLIER)
        is_crit = random.random() < crit_chance

        dmg_inst = DamageInstance(
            base_amount=profile.base_damage + stat_bonus,
            damage_type=profile.damage_type,
            attacker_id=attacker.id,
            is_critical=is_crit,
            critical_multiplier=crit_mult,
            knockback_force=profile.knockback_force,
            status_effect_to_apply=profile.status_effect,
            status_duration=profile.status_duration
        )

        # Dispatch based on attack shape
        if profile.shape == AttackShape.MELEE_ARC:
            self._execute_melee_arc(attacker, origin, direction, profile.range_radius, profile.arc_degrees, dmg_inst)
        elif profile.shape == AttackShape.RADIAL_BURST:
            self._execute_radial_burst(attacker, origin, profile.range_radius, dmg_inst)
        elif profile.shape == AttackShape.PROJECTILE:
            self._spawn_projectile(attacker, origin, direction, profile, dmg_inst)

        return True

    def _execute_melee_arc(
        self,
        attacker: Character,
        origin: Vector2,
        direction: Vector2,
        radius: float,
        arc_degrees: float,
        dmg_instance: DamageInstance
    ) -> None:
        """Resolve melee sector cleave."""
        half_angle = math.radians(arc_degrees * 0.5)
        forward_angle = direction.angle_radians()

        # Query candidates in bounding circle
        candidates = self.entity_manager.query_radius(origin, radius)

        for target in candidates:
            if target.id == attacker.id or not isinstance(target, Character) or not target.is_alive:
                continue

            # Don't hit allies
            if attacker.has_tag("player") and target.has_tag("friendly"):
                continue
            if attacker.has_tag("enemy") and target.has_tag("enemy"):
                continue

            to_target = (target.transform.position - origin)
            dist = to_target.length()
            if dist > radius:
                continue

            target_angle = to_target.angle_radians()
            angle_diff = abs((target_angle - forward_angle + math.pi) % (2 * math.pi) - math.pi)

            if angle_diff <= half_angle:
                self._apply_damage_to_target(attacker, target, dmg_instance)

    def _execute_radial_burst(
        self,
        attacker: Character,
        origin: Vector2,
        radius: float,
        dmg_instance: DamageInstance
    ) -> None:
        """Resolve full 360 degree radial burst."""
        candidates = self.entity_manager.query_radius(origin, radius)
        for target in candidates:
            if target.id == attacker.id or not isinstance(target, Character) or not target.is_alive:
                continue

            if attacker.has_tag("player") and target.has_tag("friendly"):
                continue
            if attacker.has_tag("enemy") and target.has_tag("enemy"):
                continue

            self._apply_damage_to_target(attacker, target, dmg_instance)

    def _spawn_projectile(
        self,
        attacker: Character,
        origin: Vector2,
        direction: Vector2,
        profile: AttackProfile,
        dmg_instance: DamageInstance
    ) -> None:
        """Instantiate moving projectile."""
        proj = Projectile(
            name=f"{profile.name}_Proj",
            damage=dmg_instance,
            speed=profile.projectile_speed,
            direction=direction,
            max_range=profile.range_radius,
            pierce_count=profile.pierce_count
        )
        proj.transform.position = origin + direction * 16.0
        if attacker.has_tag("player"):
            proj.add_tag("player_projectile")
        else:
            proj.add_tag("enemy_projectile")

        self.projectiles.append(proj)

    def _apply_damage_to_target(
        self,
        attacker: Entity,
        target: Character,
        dmg_instance: DamageInstance
    ) -> None:
        """Calculate mitigation, apply damage, knockback, floating text, and check death."""
        if target.is_invulnerable or not target.is_alive:
            return

        final_dmg, is_crit = CombatFormulas.resolve_damage(dmg_instance, target.stats)
        actual_taken = target.stats.take_damage(final_dmg)

        # Apply Knockback
        if dmg_instance.knockback_force > 0:
            impulse = CombatFormulas.calculate_knockback_impulse(
                attacker.transform.position,
                target.transform.position,
                dmg_instance.knockback_force
            )
            target.transform.add_impulse(impulse)

        # Floating combat text
        color = "#FFD700" if is_crit else ("#FF4444" if dmg_instance.damage_type == DamageType.PHYSICAL else "#44AAFF")
        text = f"{int(actual_taken)}!" if is_crit else f"{int(actual_taken)}"
        self.floating_texts.append(
            FloatingCombatText(
                text=text,
                position=target.transform.position + Vector2(random.uniform(-10, 10), -20),
                color=color
            )
        )

        # Dispatch Damage Event
        self.event_bus.dispatch(
            CombatDamageEvent(
                attacker_id=attacker.id,
                target_id=target.id,
                damage_amount=actual_taken,
                damage_type=dmg_instance.damage_type.value,
                is_critical=is_crit
            )
        )

        # Check death
        if not target.stats.is_alive:
            target.destroy()
            self.event_bus.dispatch(
                EntityDiedEvent(
                    entity_id=target.id,
                    killer_id=attacker.id
                )
            )

    def update(self, dt: float) -> None:
        """Update active projectile simulations and tick cooldowns."""
        # 1. Update cooldown timers
        for entity_id, cds in self.cooldowns.items():
            for atk_id in list(cds.keys()):
                if cds[atk_id] > 0:
                    cds[atk_id] -= dt

        # 2. Update projectiles
        for proj in list(self.projectiles):
            proj.update(dt)
            if not proj.is_alive:
                self.projectiles.remove(proj)
                continue

            # Query overlapping entities
            candidates = self.entity_manager.query_rect(proj.bounding_box)
            for target in candidates:
                if not isinstance(target, Character) or not target.is_alive:
                    continue
                if target.id == proj.damage.attacker_id or target.id in proj.hit_entities:
                    continue

                # Team checks
                if proj.has_tag("player_projectile") and target.has_tag("friendly"):
                    continue
                if proj.has_tag("enemy_projectile") and target.has_tag("enemy"):
                    continue

                self._apply_damage_to_target(proj, target, proj.damage)
                should_continue = proj.on_hit(target.id)
                if not should_continue:
                    if proj in self.projectiles:
                        self.projectiles.remove(proj)
                    break

        # 3. Update floating combat texts
        for ft in list(self.floating_texts):
            ft.lifetime -= dt
            ft.position = ft.position + ft.velocity * dt
            if ft.lifetime <= 0:
                self.floating_texts.remove(ft)
