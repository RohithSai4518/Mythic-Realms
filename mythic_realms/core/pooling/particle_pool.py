"""
Mythic Realms - Pooled Particle & VFX System
============================================
Recyclable particle emitters, fire embers, blood splatters, and magic sparks.
"""

import random
from typing import Any, List

from mythic_realms.core.pooling.pool_manager import ObjectPool, PooledObject
from mythic_realms.math_2d.vector2 import Vector2


class Particle(PooledObject):
    def __init__(self):
        super().__init__()
        self.position = Vector2(0, 0)
        self.velocity = Vector2(0, 0)
        self.color_hex = "#FFFFFF"
        self.size = 2.0
        self.alpha = 1.0
        self.lifetime = 1.0
        self.max_lifetime = 1.0
        self.gravity = 0.0

    def reset(self) -> None:
        super().reset()
        self.position = Vector2(0, 0)
        self.velocity = Vector2(0, 0)
        self.alpha = 1.0
        self.lifetime = 1.0

    def activate(self, **kwargs: Any) -> None:
        super().activate(**kwargs)
        self.position = kwargs.get("pos", Vector2(0, 0))
        self.velocity = kwargs.get("vel", Vector2(0, 0))
        self.color_hex = kwargs.get("color", "#FFD700")
        self.size = kwargs.get("size", 3.0)
        self.max_lifetime = kwargs.get("life", 0.8)
        self.lifetime = self.max_lifetime
        self.gravity = kwargs.get("gravity", 0.0)
        self.alpha = 1.0

    def update(self, dt: float) -> bool:
        """Returns False when particle expires."""
        if not self.is_active:
            return False

        self.lifetime -= dt
        if self.lifetime <= 0:
            return False

        if self.gravity != 0:
            self.velocity = Vector2(self.velocity.x, self.velocity.y + self.gravity * dt)

        self.position = self.position + (self.velocity * dt)
        self.alpha = max(0.0, self.lifetime / self.max_lifetime)
        return True


class ParticleEmitter:
    """Manages active particles using a recycled pool."""

    def __init__(self, pool_capacity: int = 400):
        self.pool = ObjectPool[Particle](factory=lambda: Particle(), initial_capacity=100, max_capacity=pool_capacity)
        self.active_particles: List[Particle] = []

    def burst(
        self,
        pos: Vector2,
        count: int = 12,
        color: str = "#FF4500",
        speed_range: tuple = (30.0, 120.0),
        life: float = 0.6
    ) -> None:
        for _ in range(count):
            angle = random.uniform(0, 6.28318)
            spd = random.uniform(*speed_range)
            vel = Vector2(spd * random.choice([-1, 1]) * random.random(), spd * random.choice([-1, 1]) * random.random())
            p = self.pool.acquire(pos=pos, vel=vel, color=color, life=life)
            self.active_particles.append(p)

    def update(self, dt: float) -> None:
        surviving = []
        for p in self.active_particles:
            if p.update(dt):
                surviving.append(p)
            else:
                self.pool.release(p)
        self.active_particles = surviving
