"""
Mythic Realms - Advanced Camera Controller
==========================================
Camera tracking with lerp dampening, lookahead offset, deadzones,
screen shake impulse damping, and cinematic cutscene focus paths.
"""

from enum import Enum, auto
import math
import random
from typing import List, Optional, Tuple

from mythic_realms.math_2d.rect import Rect
from mythic_realms.math_2d.vector2 import Vector2


class CameraMode(str, Enum):
    FOLLOW_TARGET = "FOLLOW_TARGET"
    FIXED_POSITION = "FIXED_POSITION"
    CINEMATIC_PATH = "CINEMATIC_PATH"
    FREE_ROAM = "FREE_ROAM"


class CameraShake:
    """Trauma-based non-linear screen shake model."""

    def __init__(self, decay_rate: float = 1.8, max_offset: float = 24.0, max_angle: float = 0.08):
        self.trauma: float = 0.0 # 0.0 to 1.0
        self.decay_rate: float = decay_rate
        self.max_offset: float = max_offset
        self.max_angle: float = max_angle
        self.offset: Vector2 = Vector2(0, 0)
        self.angle: float = 0.0

    def add_trauma(self, amount: float) -> None:
        self.trauma = min(1.0, self.trauma + amount)

    def update(self, dt: float) -> None:
        if self.trauma > 0:
            self.trauma = max(0.0, self.trauma - self.decay_rate * dt)
            # Square trauma for dramatic falloff
            shake = self.trauma * self.trauma
            self.offset = Vector2(
                self.max_offset * shake * random.uniform(-1.0, 1.0),
                self.max_offset * shake * random.uniform(-1.0, 1.0)
            )
            self.angle = self.max_angle * shake * random.uniform(-1.0, 1.0)
        else:
            self.offset = Vector2(0, 0)
            self.angle = 0.0


class CinematicKeyframe:
    def __init__(self, target_pos: Vector2, zoom: float = 1.0, hold_time: float = 1.0, transition_time: float = 1.5):
        self.target_pos = target_pos
        self.zoom = zoom
        self.hold_time = hold_time
        self.transition_time = transition_time


class AdvancedCameraController:
    def __init__(self, viewport_width: float = 1280.0, viewport_height: float = 720.0):
        self.viewport_width = viewport_width
        self.viewport_height = viewport_height
        self.position = Vector2(0, 0)
        self.target_position = Vector2(0, 0)
        self.mode = CameraMode.FOLLOW_TARGET
        self.smooth_factor = 8.0 # Higher = faster follow
        self.lookahead_dist = 40.0
        self.zoom = 1.0
        self.target_zoom = 1.0

        self.shake = CameraShake()
        self.bounds: Optional[Rect] = None

        # Cinematic sequencer
        self.keyframes: List[CinematicKeyframe] = []
        self.current_keyframe_idx: int = 0
        self.keyframe_elapsed: float = 0.0

    def set_bounds(self, min_x: float, min_y: float, max_x: float, max_y: float) -> None:
        self.bounds = Rect(min_x, min_y, max_x - min_x, max_y - min_y)

    def follow(self, target_pos: Vector2, velocity: Optional[Vector2] = None) -> None:
        if self.mode != CameraMode.FOLLOW_TARGET:
            return

        lookahead = Vector2(0, 0)
        if velocity and velocity.magnitude() > 10.0:
            lookahead = velocity.normalized() * self.lookahead_dist

        self.target_position = target_pos + lookahead

    def add_shake(self, trauma: float) -> None:
        self.shake.add_trauma(trauma)

    def update(self, dt: float) -> None:
        self.shake.update(dt)

        if self.mode == CameraMode.FOLLOW_TARGET or self.mode == CameraMode.CINEMATIC_PATH:
            # Exponential lerp smoothing
            t = 1.0 - math.exp(-self.smooth_factor * dt)
            self.position = self.position.lerp(self.target_position, t)

        # Smooth zoom
        zt = 1.0 - math.exp(-6.0 * dt)
        self.zoom += (self.target_zoom - self.zoom) * zt

        # Clamp to world bounds
        if self.bounds:
            hw = (self.viewport_width * 0.5) / self.zoom
            hh = (self.viewport_height * 0.5) / self.zoom

            clamped_x = max(self.bounds.left + hw, min(self.bounds.right - hw, self.position.x))
            clamped_y = max(self.bounds.top + hh, min(self.bounds.bottom - hh, self.position.y))
            self.position = Vector2(clamped_x, clamped_y)

    @property
    def final_screen_origin(self) -> Vector2:
        """Top-left world coordinates of camera view including screen shake."""
        hw = (self.viewport_width * 0.5) / self.zoom
        hh = (self.viewport_height * 0.5) / self.zoom
        return (self.position + self.shake.offset) - Vector2(hw, hh)

    def world_to_screen(self, world_point: Vector2) -> Vector2:
        origin = self.final_screen_origin
        return (world_point - origin) * self.zoom

    def screen_to_world(self, screen_point: Vector2) -> Vector2:
        origin = self.final_screen_origin
        return origin + (screen_point / self.zoom)
