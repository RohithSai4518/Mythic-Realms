"""
Mythic Realms - AI Sensory Perception System
============================================
Vision cone field-of-view checks, line-of-sight raycasts, auditory alerts,
and proximity threat evaluation for enemies and NPCs.
"""

from dataclasses import dataclass
import math
from typing import Callable, Optional

from mythic_realms.entities.character import Character, Direction
from mythic_realms.math_2d.raycast import Raycast2D
from mythic_realms.math_2d.vector2 import Vector2


@dataclass
class VisionSense:
    sight_radius: float = 240.0
    field_of_view_degrees: float = 120.0
    loss_sight_radius: float = 360.0


@dataclass
class HearingSense:
    hearing_radius: float = 180.0


class AIPerception:
    """Calculates sensory detection of player and points of interest."""
    def __init__(
        self,
        vision: Optional[VisionSense] = None,
        hearing: Optional[HearingSense] = None,
        is_obstacle_between: Optional[Callable[[Vector2, Vector2], bool]] = None
    ):
        self.vision = vision or VisionSense()
        self.hearing = hearing or HearingSense()
        self.is_obstacle_between = is_obstacle_between or (lambda a, b: False)

    def can_see_target(
        self,
        observer_pos: Vector2,
        observer_facing: Direction,
        target_pos: Vector2,
        is_already_alerted: bool = False
    ) -> bool:
        """Evaluate if target is within sight radius, FOV cone, and unblocked."""
        diff = target_pos - observer_pos
        dist = diff.length()
        max_dist = self.vision.loss_sight_radius if is_already_alerted else self.vision.sight_radius

        if dist > max_dist:
            return False

        # If already alerted, 360 degree tracking within loss_sight_radius
        if not is_already_alerted:
            facing_map = {
                Direction.UP: Vector2.up(),
                Direction.DOWN: Vector2.down(),
                Direction.LEFT: Vector2.left(),
                Direction.RIGHT: Vector2.right(),
            }
            facing_vec = facing_map.get(observer_facing, Vector2.down())
            forward_angle = facing_vec.angle_radians()
            target_angle = diff.angle_radians()

            angle_diff = abs((target_angle - forward_angle + math.pi) % (2 * math.pi) - math.pi)
            half_fov = math.radians(self.vision.field_of_view_degrees * 0.5)

            if angle_diff > half_fov:
                return False

        # Line of sight raycast check
        if self.is_obstacle_between(observer_pos, target_pos):
            return False

        return True

    def can_hear_target(self, observer_pos: Vector2, sound_pos: Vector2, sound_volume: float = 1.0) -> bool:
        """Evaluate if acoustic sound reaches observer ear radius."""
        dist = (sound_pos - observer_pos).length()
        effective_radius = self.hearing.hearing_radius * sound_volume
        return dist <= effective_radius
