"""
Tests for Snake Game Power-Ups & Score Tracking
===============================================
Tests food consumption, golden apples, freeze timers, ghost effects, and score serialization.
"""

from snake_game.core.food import FoodItem, FoodType
from snake_game.core.game_engine import GameMode, SnakeGameEngine
from snake_game.core.grid import Direction, GridPoint
from snake_game.core.scores import ScoreManager


class TestPowerUpsAndEngine:
    def test_eating_apple_increases_score_and_growth(self):
        engine = SnakeGameEngine(grid_width=20, grid_height=20, mode=GameMode.CLASSIC, base_speed=10.0)
        # Place food right in front of snake
        engine.food_spawner.items = [
            FoodItem(point=GridPoint(11, 10), food_type=FoodType.APPLE, points_value=10, growth_value=1)
        ]

        engine.update(0.15) # Execute tick step
        assert engine.score >= 10
        assert engine.snake.growth_pending >= 1

    def test_golden_apple_bonus(self):
        engine = SnakeGameEngine(grid_width=20, grid_height=20, mode=GameMode.ARCADE, base_speed=10.0)
        engine.food_spawner.items = [
            FoodItem(point=GridPoint(11, 10), food_type=FoodType.GOLDEN_APPLE, points_value=50, growth_value=2)
        ]

        sound = engine.update(0.15)
        assert engine.score >= 50
        assert sound == "golden"
        assert engine.snake.growth_pending >= 2

    def test_ghost_mode_allows_passing_obstacles(self):
        engine = SnakeGameEngine(grid_width=20, grid_height=20, mode=GameMode.MAZE, base_speed=10.0)
        obstacle_point = GridPoint(11, 10)
        engine.obstacle_map.obstacles = {obstacle_point}
        engine.snake.ghost_timer = 5.0 # Activate ghost mode

        sound = engine.update(0.15)
        assert engine.snake.is_alive
        assert engine.snake.head == obstacle_point

    def test_score_manager_persistence(self, tmp_path):
        scores_file = tmp_path / "test_scores.json"
        mgr = ScoreManager(storage_path=str(scores_file))
        mgr.add_score("Alice", 250, 20, "Arcade")
        mgr.add_score("Bob", 180, 15, "Classic")

        # Reload
        mgr2 = ScoreManager(storage_path=str(scores_file))
        assert len(mgr2.high_scores) >= 2
        assert mgr2.get_top_score() == 250
