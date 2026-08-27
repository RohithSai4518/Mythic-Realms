"""
Mythic Realms - Scene Stack & Lifecycle Coordinator
===================================================
Manages active scenes, transition overlays, modal stacking, and scene routing.
"""

from typing import Any, Dict, List, Optional, Type

from mythic_realms.core.logger import GameLogger, LogChannel
from mythic_realms.core.scenes.scene import Scene, SceneState
from mythic_realms.core.scenes.transitions import SceneTransition, TransitionType


class SceneManager:
    def __init__(self):
        self._scene_registry: Dict[str, Type[Scene]] = {}
        self._scene_stack: List[Scene] = []
        self._active_transition: Optional[SceneTransition] = None
        self._pending_scene: Optional[Scene] = None
        self._logger = GameLogger.get_logger("SCENE")

    def register(self, scene_id: str, scene_cls: Type[Scene]) -> None:
        self._scene_registry[scene_id] = scene_cls

    @property
    def current_scene(self) -> Optional[Scene]:
        return self._scene_stack[-1] if self._scene_stack else None

    @property
    def is_transitioning(self) -> bool:
        return self._active_transition is not None and self._active_transition.is_active

    def switch_scene(
        self,
        scene_id: str,
        transition: TransitionType = TransitionType.FADE_BLACK,
        duration: float = 0.4,
        **kwargs: Any
    ) -> bool:
        """Replace current scene with a new scene using transition."""
        if scene_id not in self._scene_registry:
            self._logger.error(f"Scene '{scene_id}' not found in registry")
            return False

        scene_cls = self._scene_registry[scene_id]
        new_scene = scene_cls(scene_id)

        if transition == TransitionType.NONE or duration <= 0:
            self._perform_switch(new_scene, **kwargs)
            return True

        self._pending_scene = new_scene

        def on_mid():
            self._perform_switch(self._pending_scene, **kwargs) # type: ignore
            self._pending_scene = None

        self._active_transition = SceneTransition(
            transition_type=transition,
            duration=duration,
            on_midpoint=on_mid
        )
        return True

    def _perform_switch(self, new_scene: Scene, **kwargs: Any) -> None:
        while self._scene_stack:
            old = self._scene_stack.pop()
            old.on_exit()

        self._scene_stack.append(new_scene)
        new_scene.on_enter(**kwargs)
        self._logger.info(LogChannel.CORE, f"Switched to scene: {new_scene.name} ({new_scene.scene_id})")

    def push_modal(self, scene_id: str, **kwargs: Any) -> bool:
        """Push a modal scene (e.g. Pause Menu, Dialogue, Inventory) on top of the stack."""
        if scene_id not in self._scene_registry:
            return False

        if self.current_scene:
            self.current_scene.on_pause()

        scene_cls = self._scene_registry[scene_id]
        modal = scene_cls(scene_id)
        self._scene_stack.append(modal)
        modal.on_enter(**kwargs)
        return True

    def pop_modal(self) -> Optional[Scene]:
        """Pop the top modal scene and resume underlying scene."""
        if len(self._scene_stack) <= 1:
            return None

        popped = self._scene_stack.pop()
        popped.on_exit()

        if self.current_scene:
            self.current_scene.on_resume()

        return popped

    def update(self, dt: float) -> None:
        if self._active_transition:
            self._active_transition.update(dt)
            if self._active_transition.is_complete:
                self._active_transition = None

        if self.current_scene and not self.is_transitioning:
            self.current_scene.update(dt)

    def render(self, renderer: Any) -> None:
        # Render stack bottom-to-top for transparent modal scenes
        start_idx = 0
        for i in range(len(self._scene_stack) - 1, -1, -1):
            if not self._scene_stack[i].is_transparent:
                start_idx = i
                break

        for i in range(start_idx, len(self._scene_stack)):
            self._scene_stack[i].render(renderer)

        if self._active_transition:
            # Render transition fade overlay
            pass
