"""
Mythic Realms - Base Scene Lifecycle
====================================
Interface and base classes for game scenes, supporting enter, exit,
update, render, and lifecycle transition hooks.
"""

from abc import ABC, abstractmethod
from enum import Enum, auto
from typing import Any, Dict, List, Optional, Set


class SceneState(str, Enum):
    INACTIVE = "INACTIVE"
    ENTERING = "ENTERING"
    ACTIVE = "ACTIVE"
    PAUSED = "PAUSED"
    EXITING = "EXITING"
    DESTROYED = "DESTROYED"


class Scene(ABC):
    """Abstract base class for all game scenes."""

    def __init__(self, scene_id: str, name: str = "Scene"):
        self.scene_id: str = scene_id
        self.name: str = name
        self.state: SceneState = SceneState.INACTIVE
        self.params: Dict[str, Any] = {}
        self.is_transparent: bool = False # If True, underlying scenes can still render
        self.transition_progress: float = 0.0
        self.elapsed_time: float = 0.0

    def on_enter(self, **kwargs: Any) -> None:
        """Called when scene is pushed or transitioned into."""
        self.params = kwargs
        self.state = SceneState.ACTIVE
        self.elapsed_time = 0.0

    def on_exit(self) -> None:
        """Called when scene is popped or transitioned out of."""
        self.state = SceneState.INACTIVE

    def on_pause(self) -> None:
        """Called when a modal scene is pushed on top of this scene."""
        self.state = SceneState.PAUSED

    def on_resume(self) -> None:
        """Called when the scene above this one is popped."""
        self.state = SceneState.ACTIVE

    @abstractmethod
    def update(self, dt: float) -> None:
        """Update scene simulation."""
        self.elapsed_time += dt

    @abstractmethod
    def render(self, renderer: Any) -> None:
        """Render scene visuals."""
        pass

    def handle_input(self, action: str, data: Any = None) -> bool:
        """Handle input event. Return True if input was consumed."""
        return False
