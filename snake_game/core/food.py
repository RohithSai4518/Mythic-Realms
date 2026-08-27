"""
Snake Game - Food & Power-Ups
=============================
Regular food, golden apples, freeze clocks, ghost potions, and speed boosts.
"""

from dataclasses import dataclass
from enum import Enum, auto
import random
from typing import List, Optional, Set

from snake_game.core.grid import GameGrid, GridPoint


class FoodType(Enum):
    APPLE = "APPLE"             # Regular food (+10 score, +1 length)
    GOLDEN_APPLE = "GOLDEN"     # Rare (+50 score, +2 length, temporary timer)
    SPEED_BOOST = "SPEED"       # Increases speed (+25 score, fast movement for 6s)
    FREEZE = "FREEZE"           # Slows time (+20 score, relaxed pacing for 8s)
    GHOST = "GHOST"             # Pass through own body / walls for 5s (+30 score)
    BOMB = "BOMB"               # Hazard (-30 score or tail reduction if touched)


@dataclass
class FoodItem:
    point: GridPoint
    food_type: FoodType = FoodType.APPLE
    points_value: int = 10
    growth_value: int = 1
    lifespan: Optional[float] = None # None means permanent until eaten
    max_lifespan: float = 10.0

    def update(self, dt: float) -> bool:
        """Returns True if still alive, False if expired."""
        if self.lifespan is not None:
            self.lifespan -= dt
            return self.lifespan > 0
        return True


class FoodSpawner:
    def __init__(self, grid: GameGrid, arcade_mode: bool = False):
        self.grid = grid
        self.arcade_mode = arcade_mode
        self.items: List[FoodItem] = []
        self.powerup_timer: float = 0.0

    def spawn_regular_food(self, occupied_points: Set[GridPoint]) -> Optional[FoodItem]:
        available = self.grid.get_all_cells() - occupied_points
        if not available:
            return None

        p = random.choice(list(available))
        item = FoodItem(point=p, food_type=FoodType.APPLE, points_value=10, growth_value=1)
        self.items.append(item)
        return item

    def update(self, dt: float, occupied_points: Set[GridPoint]) -> None:
        # Update existing food decay
        surviving = []
        for item in self.items:
            if item.update(dt):
                surviving.append(item)
        self.items = surviving

        # In arcade mode, randomly spawn temporary power-ups
        if self.arcade_mode:
            self.powerup_timer += dt
            if self.powerup_timer >= 7.0 and len(self.items) < 4:
                self.powerup_timer = 0.0
                if random.random() < 0.65:
                    self.spawn_special_powerup(occupied_points)

    def spawn_special_powerup(self, occupied_points: Set[GridPoint]) -> Optional[FoodItem]:
        existing_points = {item.point for item in self.items}
        available = self.grid.get_all_cells() - occupied_points - existing_points
        if not available:
            return None

        p = random.choice(list(available))
        choice = random.choices(
            [FoodType.GOLDEN_APPLE, FoodType.FREEZE, FoodType.SPEED_BOOST, FoodType.GHOST],
            weights=[40, 25, 20, 15],
            k=1
        )[0]

        if choice == FoodType.GOLDEN_APPLE:
            item = FoodItem(p, FoodType.GOLDEN_APPLE, points_value=50, growth_value=2, lifespan=8.0, max_lifespan=8.0)
        elif choice == FoodType.FREEZE:
            item = FoodItem(p, FoodType.FREEZE, points_value=20, growth_value=1, lifespan=7.0, max_lifespan=7.0)
        elif choice == FoodType.SPEED_BOOST:
            item = FoodItem(p, FoodType.SPEED_BOOST, points_value=25, growth_value=1, lifespan=7.0, max_lifespan=7.0)
        else: # GHOST
            item = FoodItem(p, FoodType.GHOST, points_value=35, growth_value=1, lifespan=6.0, max_lifespan=6.0)

        self.items.append(item)
        return item

    def consume_at(self, p: GridPoint) -> Optional[FoodItem]:
        for i, item in enumerate(self.items):
            if item.point == p:
                return self.items.pop(i)
        return None
