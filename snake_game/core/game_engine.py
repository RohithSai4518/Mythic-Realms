"""
Snake Game - Master Game Engine
===============================
Game coordinator handling tick rate, speed acceleration, food interaction,
power-up activation, score calculations, and state transitions.
"""

from enum import Enum, auto
import time
from typing import Dict, List, Optional, Set

from snake_game.core.food import FoodItem, FoodSpawner, FoodType
from snake_game.core.grid import Direction, GameGrid, GridPoint
from snake_game.core.obstacles import MapTemplates, ObstacleMap
from snake_game.core.scores import ScoreManager
from snake_game.core.snake import Snake


class GameMode(str, Enum):
    CLASSIC = "Classic"         # Standard walls, continuous food
    ARCADE = "Arcade"           # Power-ups, golden apples, freeze, ghost
    MAZE = "Maze"               # Obstacles & corridors


class GameState(str, Enum):
    MENU = "MENU"
    PLAYING = "PLAYING"
    PAUSED = "PAUSED"
    GAME_OVER = "GAME_OVER"


class SnakeGameEngine:
    def __init__(
        self,
        grid_width: int = 30,
        grid_height: int = 20,
        mode: GameMode = GameMode.ARCADE,
        base_speed: float = 5.5, # Steps per second
        wrap_walls: bool = False
    ):
        self.grid = GameGrid(grid_width, grid_height, wrap_walls=wrap_walls)
        self.mode = mode
        self.base_speed = base_speed
        self.state = GameState.PLAYING

        self.snake = Snake(GridPoint(grid_width // 2, grid_height // 2))
        self.food_spawner = FoodSpawner(self.grid, arcade_mode=(mode == GameMode.ARCADE))
        self.score_manager = ScoreManager("scores.json")

        self.score: int = 0
        self.combo: int = 1
        self.combo_timer: float = 0.0

        # Obstacles
        if mode == GameMode.MAZE:
            self.obstacle_map = MapTemplates.get_center_cross(grid_width, grid_height)
        else:
            self.obstacle_map = MapTemplates.get_classic_empty(grid_width, grid_height)

        self.accumulator: float = 0.0
        self.last_tick_time = time.perf_counter()

        # Seed initial food
        self.food_spawner.spawn_regular_food(self._get_all_occupied_points())

    def _get_all_occupied_points(self) -> Set[GridPoint]:
        return self.snake.get_body_set() | self.obstacle_map.obstacles

    @property
    def current_speed(self) -> float:
        """Calculate active tick step rate based on score, freeze, and speed boosts."""
        # Baseline speed escalates slightly with score
        speed = self.base_speed + (self.score // 50) * 0.5
        speed = min(22.0, speed) # Cap maximum speed

        if self.snake.is_frozen:
            speed *= 0.55
        elif self.snake.is_speed_boosted:
            speed *= 1.45

        return speed

    def restart(self) -> None:
        self.snake = Snake(GridPoint(self.grid.width // 2, self.grid.height // 2))
        self.food_spawner.items.clear()
        self.score = 0
        self.combo = 1
        self.combo_timer = 0.0
        self.state = GameState.PLAYING
        self.accumulator = 0.0
        self.last_tick_time = time.perf_counter()
        self.food_spawner.spawn_regular_food(self._get_all_occupied_points())

    def toggle_pause(self) -> None:
        if self.state == GameState.PLAYING:
            self.state = GameState.PAUSED
        elif self.state == GameState.PAUSED:
            self.state = GameState.PLAYING

    def handle_input(self, direction_str: str) -> None:
        if self.state == GameState.PLAYING:
            d = Direction.from_str(direction_str)
            if d != Direction.NONE:
                self.snake.queue_direction(d)

    def update(self, dt: float) -> Optional[str]:
        """Update simulation. Returns sound effect event string if an event triggered."""
        if self.state != GameState.PLAYING:
            return None

        sound_event = None

        # Update snake active timers
        self.snake.update_timers(dt)

        # Update food spawns and lifespans
        self.food_spawner.update(dt, self._get_all_occupied_points())

        # Update combo multiplier countdown
        if self.combo > 1:
            self.combo_timer -= dt
            if self.combo_timer <= 0:
                self.combo = 1

        # Fixed step accumulation
        step_interval = 1.0 / self.current_speed
        self.accumulator += dt

        while self.accumulator >= step_interval:
            self.accumulator -= step_interval

            # Step snake movement
            alive = self.snake.step(self.grid, self.obstacle_map.obstacles)
            if not alive:
                self.state = GameState.GAME_OVER
                self.score_manager.add_score("Hero", self.score, self.snake.length, self.mode.value)
                return "crash"

            # Check food consumption
            consumed = self.food_spawner.consume_at(self.snake.head)
            if consumed:
                # Apply growth and score
                self.snake.grow(consumed.growth_value)
                added_points = consumed.points_value * self.combo
                self.score += added_points
                self.snake.stats.apples_eaten += 1

                # Combo acceleration
                self.combo = min(4, self.combo + 1)
                self.combo_timer = 4.0

                # Apply powerup effects
                if consumed.food_type == FoodType.GOLDEN_APPLE:
                    self.snake.stats.golden_eaten += 1
                    sound_event = "golden"
                elif consumed.food_type == FoodType.FREEZE:
                    self.snake.freeze_timer = 8.0
                    self.snake.stats.powerups_collected += 1
                    sound_event = "powerup"
                elif consumed.food_type == FoodType.SPEED_BOOST:
                    self.snake.speed_boost_timer = 6.0
                    self.snake.stats.powerups_collected += 1
                    sound_event = "boost"
                elif consumed.food_type == FoodType.GHOST:
                    self.snake.ghost_timer = 5.0
                    self.snake.stats.powerups_collected += 1
                    sound_event = "ghost"
                else:
                    sound_event = "eat"

                # Ensure at least 1 regular apple exists on grid
                has_apple = any(f.food_type == FoodType.APPLE for f in self.food_spawner.items)
                if not has_apple:
                    self.food_spawner.spawn_regular_food(self._get_all_occupied_points())

        return sound_event

    def get_render_state(self) -> Dict:
        """Returns JSON-serializable snapshot of game state."""
        return {
            "grid": {"width": self.grid.width, "height": self.grid.height},
            "state": self.state.value,
            "mode": self.mode.value,
            "score": self.score,
            "high_score": self.score_manager.get_top_score(self.mode.value),
            "length": self.snake.length,
            "speed": round(self.current_speed, 1),
            "combo": self.combo,
            "snake": {
                "head": {"x": self.snake.head.x, "y": self.snake.head.y},
                "body": [{"x": p.x, "y": p.y} for p in self.snake.body],
                "direction": {"x": self.snake.current_direction.x, "y": self.snake.current_direction.y},
                "is_ghost": self.snake.is_ghost,
                "is_frozen": self.snake.is_frozen,
                "is_boosted": self.snake.is_speed_boosted,
                "ghost_time": round(self.snake.ghost_timer, 1),
                "freeze_time": round(self.snake.freeze_timer, 1),
            },
            "food": [
                {
                    "x": f.point.x,
                    "y": f.point.y,
                    "type": f.food_type.value,
                    "lifespan_ratio": (f.lifespan / f.max_lifespan) if f.lifespan else 1.0
                }
                for f in self.food_spawner.items
            ],
            "obstacles": [{"x": p.x, "y": p.y} for p in self.obstacle_map.obstacles],
            "top_scores": [
                {"name": s.player_name, "score": s.score, "length": s.length, "mode": s.mode}
                for s in self.score_manager.high_scores[:5]
            ]
        }
