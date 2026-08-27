"""
Mythic Realms - Object Pooling Framework
========================================
High-efficiency memory recycling for high-frequency game objects:
particles, floating damage numbers, projectiles, and spell VFX.
"""

from abc import ABC, abstractmethod
from typing import Any, Callable, Dict, Generic, List, Optional, TypeVar

T = TypeVar("T")


class PooledObject(ABC):
    """Interface for recyclable objects managed by a pool."""

    def __init__(self):
        self._is_active_in_pool: bool = False

    @property
    def is_active(self) -> bool:
        return self._is_active_in_pool

    @abstractmethod
    def reset(self) -> None:
        """Reset object state before returning to pool."""
        self._is_active_in_pool = False

    def activate(self, **kwargs: Any) -> None:
        """Initialize object state when acquired from pool."""
        self._is_active_in_pool = True


class ObjectPool(Generic[T]):
    """Generic fixed-capacity or auto-expanding pool."""

    def __init__(
        self,
        factory: Callable[[], T],
        initial_capacity: int = 50,
        max_capacity: int = 500
    ):
        self.factory = factory
        self.max_capacity = max_capacity
        self._available: List[T] = []
        self._active: List[T] = []

        # Pre-warm pool
        for _ in range(initial_capacity):
            obj = self.factory()
            self._available.append(obj)

    @property
    def active_count(self) -> int:
        return len(self._active)

    @property
    def available_count(self) -> int:
        return len(self._available)

    def acquire(self, **kwargs: Any) -> T:
        if self._available:
            obj = self._available.pop()
        else:
            if len(self._active) >= self.max_capacity:
                # Force-recycle oldest active object
                obj = self._active.pop(0)
                if hasattr(obj, "reset"):
                    obj.reset()
            else:
                obj = self.factory()

        if hasattr(obj, "activate"):
            obj.activate(**kwargs)

        self._active.append(obj)
        return obj

    def release(self, obj: T) -> None:
        if obj in self._active:
            self._active.remove(obj)
            if hasattr(obj, "reset"):
                obj.reset()
            if len(self._available) < self.max_capacity:
                self._available.append(obj)

    def release_all(self) -> None:
        while self._active:
            obj = self._active.pop()
            if hasattr(obj, "reset"):
                obj.reset()
            self._available.append(obj)


class PoolManager:
    """Central registry of named object pools."""
    _pools: Dict[str, ObjectPool[Any]] = {}

    @classmethod
    def register_pool(cls, name: str, pool: ObjectPool[Any]) -> None:
        cls._pools[name] = pool

    @classmethod
    def get_pool(cls, name: str) -> Optional[ObjectPool[Any]]:
        return cls._pools.get(name)

    @classmethod
    def acquire(cls, name: str, **kwargs: Any) -> Optional[Any]:
        pool = cls.get_pool(name)
        return pool.acquire(**kwargs) if pool else None

    @classmethod
    def release(cls, name: str, obj: Any) -> None:
        pool = cls.get_pool(name)
        if pool:
            pool.release(obj)
