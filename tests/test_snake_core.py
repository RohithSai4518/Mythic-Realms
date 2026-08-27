"""
Tests for Snake Game Core Mechanics
===================================
Tests movement, growth, direction queuing, wall collision, and self-collision.
"""

from snake_game.core.grid import Direction, GameGrid, GridPoint
from snake_game.core.snake import Snake


class TestSnakeCore:
    def test_initial_state(self):
        snake = Snake(initial_position=GridPoint(10, 10), initial_length=4)
        assert snake.length == 4
        assert snake.head == GridPoint(10, 10)
        assert snake.is_alive

    def test_movement_and_direction(self):
        grid = GameGrid(30, 20)
        snake = Snake(initial_position=GridPoint(10, 10), initial_length=3)
        snake.queue_direction(Direction.DOWN)

        alive = snake.step(grid, set())
        assert alive
        assert snake.head == GridPoint(10, 11)
        assert snake.length == 3

    def test_prevent_immediate_reverse(self):
        snake = Snake(initial_position=GridPoint(10, 10))
        assert snake.current_direction == Direction.RIGHT
        # Attempting to go LEFT while heading RIGHT should be ignored
        snake.queue_direction(Direction.LEFT)
        assert len(snake.input_queue) == 0

    def test_growth(self):
        grid = GameGrid(30, 20)
        snake = Snake(initial_position=GridPoint(10, 10), initial_length=3)
        snake.grow(2)

        snake.step(grid, set())
        assert snake.length == 4
        snake.step(grid, set())
        assert snake.length == 5
        snake.step(grid, set())
        assert snake.length == 5 # Done growing

    def test_wall_collision(self):
        grid = GameGrid(10, 10, wrap_walls=False)
        snake = Snake(initial_position=GridPoint(9, 5), initial_length=3)
        snake.queue_direction(Direction.RIGHT)

        alive = snake.step(grid, set())
        assert not alive
        assert not snake.is_alive

    def test_wall_wrapping(self):
        grid = GameGrid(10, 10, wrap_walls=True)
        snake = Snake(initial_position=GridPoint(9, 5), initial_length=3)
        snake.queue_direction(Direction.RIGHT)

        alive = snake.step(grid, set())
        assert alive
        assert snake.head == GridPoint(0, 5)

    def test_self_collision(self):
        grid = GameGrid(30, 30)
        snake = Snake(initial_position=GridPoint(15, 15), initial_length=6)
        # Form a loop: Up, Left, Down
        snake.queue_direction(Direction.UP)
        snake.step(grid, set())
        snake.queue_direction(Direction.LEFT)
        snake.step(grid, set())
        snake.queue_direction(Direction.DOWN)
        alive = snake.step(grid, set())
        assert not alive
        assert not snake.is_alive
