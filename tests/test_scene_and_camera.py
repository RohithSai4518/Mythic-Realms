"""
Automated Unit Tests - Scenes, Pooling & Camera
"""

import pytest
from mythic_realms.core.scenes.scene import Scene, SceneState
from mythic_realms.core.scenes.scene_manager import SceneManager
from mythic_realms.core.scenes.transitions import TransitionType
from mythic_realms.core.pooling.pool_manager import ObjectPool, PooledObject
from mythic_realms.core.camera.camera_controller import AdvancedCameraController, CameraMode
from mythic_realms.math_2d.vector2 import Vector2


class DummyScene(Scene):
    def update(self, dt: float) -> None:
        super().update(dt)

    def render(self, renderer) -> None:
        pass


class DummyItem(PooledObject):
    def reset(self) -> None:
        super().reset()


def test_scene_stack_and_transitions():
    sm = SceneManager()
    sm.register("dummy_1", DummyScene)
    sm.register("dummy_2", DummyScene)

    # Switch scene without transition
    assert sm.switch_scene("dummy_1", transition=TransitionType.NONE)
    assert sm.current_scene is not None
    assert sm.current_scene.state == SceneState.ACTIVE

    # Push modal
    assert sm.push_modal("dummy_2")
    assert len(sm._scene_stack) == 2

    # Pop modal
    popped = sm.pop_modal()
    assert popped is not None
    assert len(sm._scene_stack) == 1
    assert sm.current_scene.state == SceneState.ACTIVE


def test_object_pool_lifecycle():
    pool = ObjectPool[DummyItem](factory=lambda: DummyItem(), initial_capacity=5, max_capacity=10)
    assert pool.available_count == 5
    assert pool.active_count == 0

    item = pool.acquire()
    assert pool.available_count == 4
    assert pool.active_count == 1
    assert item.is_active

    pool.release(item)
    assert pool.available_count == 5
    assert pool.active_count == 0
    assert not item.is_active


def test_camera_tracking_and_shake():
    cam = AdvancedCameraController(1280, 720)
    target = Vector2(500, 300)
    cam.follow(target)

    # Tick simulation
    for _ in range(60):
        cam.update(1.0 / 60.0)

    # Camera smoothly approaches target
    assert abs(cam.position.x - 500.0) < 5.0
    assert abs(cam.position.y - 300.0) < 5.0

    # Add camera shake
    cam.add_shake(0.8)
    assert cam.shake.trauma > 0.0
    cam.update(0.1)
    assert cam.shake.offset.magnitude_squared() >= 0.0
