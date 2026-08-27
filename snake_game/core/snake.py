"""
Snake Game - Snake Entity & Movement Kinematics
================================================
Segment buffer, turn queuing, growth, self-collision, and active status effects.
"""

from collections import deque
from dataclasses import dataclass
from typing import Deque, List, Optional, Set

from snake_game.core.grid import Direction, GameGrid, GridPoint


@dataclass
class SnakeStats:
    apples_eaten: int = 0
    golden_eaten: int = 0
    powerups_collected: int = 0
    moves_count: int = 0


class Snake:
    def __init__(self, initial_position: GridPoint = GridPoint(10, 10), initial_length: int = 4):
        self.body: Deque[GridPoint] = deque()
        for i in range(initial_length):
            self.body.append(GridPoint(initial_position.x - i, initial_position.y))

        self.current_direction: GridPoint = Direction.RIGHT
        self.input_queue: Deque[GridPoint] = deque(maxlen=3)
        self.growth_pending: int = 0
        self.is_alive: bool = True
        self.stats = SnakeStats()

        # Active powerup effect timers (in seconds)
        self.speed_boost_timer: float = 0.0
        self.freeze_timer: float = 0.0
        self.ghost_timer: float = 0.0

    @property
    def head(self) -> GridPoint:
        return self.body[0]

    @property
    def length(self) -> int:
        return len(self.body)

    @property
    def is_ghost(self) -> bool:
        return self.ghost_timer > 0

    @property
    def is_frozen(self) -> bool:
        return self.freeze_timer > 0

    @property
    def is_speed_boosted(self) -> bool:
        return self.speed_boost_timer > 0

    def queue_direction(self, new_dir: GridPoint) -> None:
        if new_dir == Direction.NONE:
            return

        last_dir = self.input_queue[-1] if self.input_queue else self.current_direction
        if not Direction.is_opposite(last_dir, new_dir) and new_dir != last_dir:
            self.input_queue.append(new_dir)

    def update_timers(self, dt: float) -> None:
        if self.speed_boost_timer > 0:
            self.speed_boost_timer = max(0.0, self.speed_boost_timer - dt)
        if self.freeze_timer > 0:
            self.freeze_timer = max(0.0, self.freeze_timer - dt)
        if self.ghost_timer > 0:
            self.ghost_timer = max(0.0, self.ghost_timer - dt)

    def step(self, grid: GameGrid, obstacles: Set[GridPoint]) -> bool:
        """Advance snake by one grid step. Returns True if alive, False if died."""
        if not self.is_alive:
            return False

        if self.input_queue:
            self.current_direction = self.input_queue.popleft()

        next_head = self.head + self.current_direction
        next_head = grid.wrap_point(next_head)

        # 1. Wall Boundary Collision (if wrapping disabled)
        if not grid.is_in_bounds(next_head):
            if not self.is_ghost:
                self.is_alive = False
                return False
            else:
                next_head = grid.wrap_point(next_head)

        # 2. Obstacle Collision
        if next_head in obstacles:
            if not self.is_ghost:
                self.is_alive = False
                return False

        # 3. Self Collision Check
        # Notice: if no growth is pending, tail will move so collision with tail end is allowed
        body_points = set(list(self.body)[:-1]) if self.growth_pending == 0 else set(self.body)
        if next_head in body_points and not self.is_ghost:
            self.is_alive = False
            return False

        # Advance Head
        self.body.appendleft(next_head)
        self.stats.moves_count += 1

        if self.growth_pending > 0:
            self.growth_pending -= 1
        else:
            self.body.pop()

        return True

    def grow(self, amount: int = 1) -> None:
        self.growth_pending += amount

    def get_body_set(self) -> Set[GridPoint]:
        return set(self.body)
