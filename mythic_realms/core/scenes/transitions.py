"""
Mythic Realms - Scene Transitions
=================================
Visual transition shaders & animations: Fade to Black, Cross-Fade, Slide, and Wipe.
"""

from enum import Enum
import math
from typing import Callable, Optional


class TransitionType(str, Enum):
    NONE = "NONE"
    FADE_BLACK = "FADE_BLACK"
    CROSS_FADE = "CROSS_FADE"
    SLIDE_LEFT = "SLIDE_LEFT"
    SLIDE_RIGHT = "SLIDE_RIGHT"
    CIRCLE_WIPE = "CIRCLE_WIPE"


class SceneTransition:
    def __init__(
        self,
        transition_type: TransitionType = TransitionType.FADE_BLACK,
        duration: float = 0.5,
        on_midpoint: Optional[Callable[[], None]] = None,
        on_complete: Optional[Callable[[], None]] = None
    ):
        self.transition_type = transition_type
        self.duration = max(0.01, duration)
        self.half_duration = self.duration / 2.0
        self.elapsed = 0.0
        self.is_active = True
        self.is_complete = False
        self.midpoint_fired = False
        self.on_midpoint = on_midpoint
        self.on_complete = on_complete

    @property
    def progress(self) -> float:
        return min(1.0, self.elapsed / self.duration)

    @property
    def opacity(self) -> float:
        """Calculate transition alpha from 0.0 to 1.0 back to 0.0."""
        if self.elapsed < self.half_duration:
            return self.elapsed / self.half_duration
        else:
            return 1.0 - ((self.elapsed - self.half_duration) / self.half_duration)

    def update(self, dt: float) -> None:
        if not self.is_active:
            return

        self.elapsed += dt

        if not self.midpoint_fired and self.elapsed >= self.half_duration:
            self.midpoint_fired = True
            if self.on_midpoint:
                self.on_midpoint()

        if self.elapsed >= self.duration:
            self.is_active = False
            self.is_complete = True
            if self.on_complete:
                self.on_complete()
