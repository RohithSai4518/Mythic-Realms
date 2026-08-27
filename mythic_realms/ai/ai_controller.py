"""
Mythic Realms - AI Controller & Brain Orchestrator
==================================================
Builds behavior trees for various archetypes (Aggressive Melee, Ranged Kiter,
Patrolling Guard, Boss) and directs entity velocities and attacks.
"""

from enum import Enum, auto
import random
from typing import Callable, List, Optional

from mythic_realms.ai.behavior_tree import (
    ActionNode,
    BTNode,
    ConditionNode,
    Inverter,
    NodeStatus,
    Selector,
    Sequence,
)
from mythic_realms.ai.blackboard import Blackboard
from mythic_realms.ai.perception import AIPerception
from mythic_realms.combat.combat_manager import CombatManager
from mythic_realms.entities.character import Character, CharacterActionState, Direction
from mythic_realms.entities.stats import StatType
from mythic_realms.math_2d.vector2 import Vector2


class AIArchetype(str, Enum):
    MELEE_AGGRESSIVE = "MELEE_AGGRESSIVE"  # Charges in, slashes repeatedly
    RANGED_KITER = "RANGED_KITER"          # Maintains distance, shoots arrows/spells
    PATROL_GUARD = "PATROL_GUARD"          # Walks path, investigates noises, returns home
    DEFENSIVE = "DEFENSIVE"                # Waits for player to approach, counter-attacks
    BOSS = "BOSS"                          # Multi-phase sequence with AOEs and summons


class AIController:
    """Controls character actions and navigation using Behavior Trees."""
    def __init__(
        self,
        character: Character,
        archetype: AIArchetype = AIArchetype.MELEE_AGGRESSIVE,
        combat_manager: Optional[CombatManager] = None
    ):
        self.character = character
        self.archetype = archetype
        self.combat_manager = combat_manager
        self.blackboard = Blackboard()
        self.perception = AIPerception()

        self.patrol_points: List[Vector2] = []
        self.current_patrol_idx: int = 0
        self.attack_ability_id: str = "goblin_stab"
        self.preferred_attack_range: float = 38.0
        self.kite_min_range: float = 180.0

        self.tree: BTNode = self._build_behavior_tree()

    def _build_behavior_tree(self) -> BTNode:
        """Construct the root behavior tree composite based on archetype."""
        if self.archetype == AIArchetype.RANGED_KITER:
            return self._build_ranged_tree()
        elif self.archetype == AIArchetype.PATROL_GUARD:
            return self._build_patrol_guard_tree()
        else:
            return self._build_melee_aggressive_tree()

    def _build_melee_aggressive_tree(self) -> BTNode:
        """Selector: [ Combat Sequence, Chase Sequence, Idle/Patrol Sequence ]"""
        root = Selector("MeleeRoot")

        # 1. Attack sequence (Within melee range -> Attack)
        attack_seq = Sequence("AttackSeq")
        attack_seq.add_child(ConditionNode("IsTargetInAttackRange", self._is_target_in_attack_range))
        attack_seq.add_child(ActionNode("ExecuteMeleeAttack", self._action_attack))

        # 2. Chase sequence (Target spotted -> Navigate toward target)
        chase_seq = Sequence("ChaseSeq")
        chase_seq.add_child(ConditionNode("HasTarget", self._has_active_target))
        chase_seq.add_child(ActionNode("ChaseTarget", self._action_chase))

        # 3. Patrol / Wander
        patrol_seq = Sequence("PatrolSeq")
        patrol_seq.add_child(ActionNode("PatrolOrIdle", self._action_patrol))

        root.add_child(attack_seq)
        root.add_child(chase_seq)
        root.add_child(patrol_seq)
        return root

    def _build_ranged_tree(self) -> BTNode:
        root = Selector("RangedRoot")

        # 1. Flee / Kite if player is too close
        flee_seq = Sequence("FleeSeq")
        flee_seq.add_child(ConditionNode("IsTargetTooClose", self._is_target_too_close))
        flee_seq.add_child(ActionNode("FleeTarget", self._action_flee))

        # 2. Shoot if in preferred ranged window
        shoot_seq = Sequence("ShootSeq")
        shoot_seq.add_child(ConditionNode("IsTargetInRangedWindow", self._is_target_in_ranged_window))
        shoot_seq.add_child(ActionNode("ExecuteRangedAttack", self._action_attack))

        # 3. Approach into range
        chase_seq = Sequence("RangedChaseSeq")
        chase_seq.add_child(ConditionNode("HasTarget", self._has_active_target))
        chase_seq.add_child(ActionNode("ChaseTarget", self._action_chase))

        # 4. Idle
        root.add_child(flee_seq)
        root.add_child(shoot_seq)
        root.add_child(chase_seq)
        root.add_child(ActionNode("PatrolOrIdle", self._action_patrol))
        return root

    def _build_patrol_guard_tree(self) -> BTNode:
        root = Selector("GuardRoot")

        # 1. Attack if in range
        attack_seq = Sequence("AttackSeq")
        attack_seq.add_child(ConditionNode("IsTargetInAttackRange", self._is_target_in_attack_range))
        attack_seq.add_child(ActionNode("ExecuteMeleeAttack", self._action_attack))

        # 2. Chase if target spotted
        chase_seq = Sequence("ChaseSeq")
        chase_seq.add_child(ConditionNode("HasTarget", self._has_active_target))
        chase_seq.add_child(ActionNode("ChaseTarget", self._action_chase))

        # 3. Return to post or patrol
        root.add_child(attack_seq)
        root.add_child(chase_seq)
        root.add_child(ActionNode("Patrol", self._action_patrol))
        return root

    # --- CONDITIONS ---
    def _has_active_target(self, bb: Blackboard) -> bool:
        return bb.target_entity_id is not None

    def _is_target_in_attack_range(self, bb: Blackboard) -> bool:
        pos = bb.last_known_target_pos
        if not pos:
            return False
        dist = (pos - self.character.transform.position).length()
        return dist <= self.preferred_attack_range

    def _is_target_too_close(self, bb: Blackboard) -> bool:
        pos = bb.last_known_target_pos
        if not pos:
            return False
        dist = (pos - self.character.transform.position).length()
        return dist < self.kite_min_range

    def _is_target_in_ranged_window(self, bb: Blackboard) -> bool:
        pos = bb.last_known_target_pos
        if not pos:
            return False
        dist = (pos - self.character.transform.position).length()
        return self.kite_min_range <= dist <= self.preferred_attack_range

    # --- ACTIONS ---
    def _action_attack(self, bb: Blackboard, dt: float) -> NodeStatus:
        if not self.combat_manager or not self.character.can_act:
            return NodeStatus.FAILURE

        target_pos = bb.last_known_target_pos
        if not target_pos:
            return NodeStatus.FAILURE

        # Face target
        diff = target_pos - self.character.transform.position
        if abs(diff.x) > abs(diff.y):
            self.character.facing = Direction.RIGHT if diff.x > 0 else Direction.LEFT
        else:
            self.character.facing = Direction.DOWN if diff.y > 0 else Direction.UP

        success = self.combat_manager.trigger_attack(self.character, self.attack_ability_id, target_pos)
        return NodeStatus.SUCCESS if success else NodeStatus.RUNNING

    def _action_chase(self, bb: Blackboard, dt: float) -> NodeStatus:
        target_pos = bb.last_known_target_pos
        if not target_pos:
            return NodeStatus.FAILURE

        to_target = target_pos - self.character.transform.position
        dist = to_target.length()

        if dist <= self.preferred_attack_range * 0.9:
            self.character.transform.velocity = Vector2.zero()
            return NodeStatus.SUCCESS

        speed = self.character.stats.get_stat(StatType.MOVE_SPEED)
        self.character.transform.velocity = to_target.normalized() * speed
        return NodeStatus.RUNNING

    def _action_flee(self, bb: Blackboard, dt: float) -> NodeStatus:
        target_pos = bb.last_known_target_pos
        if not target_pos:
            return NodeStatus.FAILURE

        away_from_target = (self.character.transform.position - target_pos).normalized()
        speed = self.character.stats.get_stat(StatType.MOVE_SPEED) * 1.1
        self.character.transform.velocity = away_from_target * speed
        return NodeStatus.RUNNING

    def _action_patrol(self, bb: Blackboard, dt: float) -> NodeStatus:
        if not self.patrol_points:
            # Idle in place
            self.character.transform.velocity = Vector2.zero()
            return NodeStatus.SUCCESS

        target_point = self.patrol_points[self.current_patrol_idx]
        diff = target_point - self.character.transform.position

        if diff.length() < 16.0:
            self.current_patrol_idx = (self.current_patrol_idx + 1) % len(self.patrol_points)
            return NodeStatus.SUCCESS

        speed = self.character.stats.get_stat(StatType.MOVE_SPEED) * 0.6
        self.character.transform.velocity = diff.normalized() * speed
        return NodeStatus.RUNNING

    def update(self, dt: float, player_character: Optional[Character] = None) -> None:
        """Tick perception and behavior tree."""
        if not self.character.is_alive:
            return

        # 1. Update Perception
        if player_character and player_character.is_alive:
            sees = self.perception.can_see_target(
                self.character.transform.position,
                self.character.facing,
                player_character.transform.position,
                self.blackboard.is_alerted
            )
            if sees:
                self.blackboard.target_entity_id = player_character.id
                self.blackboard.last_known_target_pos = player_character.transform.position
                self.blackboard.is_alerted = True
            elif self.blackboard.is_alerted:
                # Retain last position for a search duration
                pass

        # 2. Tick Behavior Tree
        self.tree.tick(self.blackboard, dt)
