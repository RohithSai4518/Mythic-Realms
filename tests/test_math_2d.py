"""
Automated Tests - 2D Math, Geometry, Spatial Hash & Pathfinding
===============================================================
"""

import pytest

from mythic_realms.math_2d.circle import Circle
from mythic_realms.math_2d.pathfinding import AStarPathfinder, Heuristic
from mythic_realms.math_2d.raycast import Raycast2D
from mythic_realms.math_2d.rect import Rect
from mythic_realms.math_2d.spatial_grid import SpatialGrid
from mythic_realms.math_2d.vector2 import Vector2


class TestVector2:
    def test_arithmetic(self):
        v1 = Vector2(3.0, 4.0)
        v2 = Vector2(1.0, 2.0)
        assert v1 + v2 == Vector2(4.0, 6.0)
        assert v1 - v2 == Vector2(2.0, 2.0)
        assert v1 * 2.0 == Vector2(6.0, 8.0)
        assert v1 / 2.0 == Vector2(1.5, 2.0)

    def test_magnitude_and_normalization(self):
        v = Vector2(3.0, 4.0)
        assert v.length() == 5.0
        assert v.length_sq() == 25.0
        norm = v.normalized()
        assert pytest.approx(norm.length(), 0.0001) == 1.0
        assert Vector2.zero().normalized() == Vector2.zero()

    def test_dot_and_cross(self):
        v1 = Vector2(1.0, 0.0)
        v2 = Vector2(0.0, 1.0)
        assert v1.dot(v2) == 0.0
        assert v1.cross(v2) == 1.0

    def test_lerp_and_clamp(self):
        v1 = Vector2(0.0, 0.0)
        v2 = Vector2(10.0, 10.0)
        assert v1.lerp(v2, 0.5) == Vector2(5.0, 5.0)
        clamped = v2.clamp_magnitude(5.0)
        assert pytest.approx(clamped.length(), 0.0001) == 5.0


class TestRect:
    def test_containment(self):
        r = Rect(10, 10, 50, 50)
        assert r.contains_point((20, 20))
        assert not r.contains_point((5, 5))
        assert not r.contains_point((70, 70))

    def test_intersection(self):
        r1 = Rect(0, 0, 20, 20)
        r2 = Rect(10, 10, 20, 20)
        r3 = Rect(50, 50, 20, 20)
        assert r1.intersects(r2)
        assert not r1.intersects(r3)
        inter = r1.intersection(r2)
        assert inter == Rect(10, 10, 10, 10)


class TestSpatialGrid:
    def test_insert_and_query(self):
        grid = SpatialGrid[str](cell_size=32.0)
        grid.insert("item1", Rect(10, 10, 10, 10))
        grid.insert("item2", Rect(100, 100, 10, 10))

        hits = grid.query_rect(Rect(0, 0, 30, 30))
        assert "item1" in hits
        assert "item2" not in hits

        rad_hits = grid.query_radius(Vector2(15, 15), 10.0)
        assert "item1" in rad_hits


class TestPathfinding:
    def test_find_simple_path(self):
        # 5x5 open grid
        pathfinder = AStarPathfinder(is_walkable=lambda x, y: 0 <= x < 5 and 0 <= y < 5)
        path = pathfinder.find_path((0, 0), (4, 4))
        assert len(path) > 0
        assert path[0] == (0, 0)
        assert path[-1] == (4, 4)

    def test_blocked_path(self):
        # Wall blocking column 2
        def walkable(x, y):
            if x == 2:
                return False
            return 0 <= x < 5 and 0 <= y < 5

        pathfinder = AStarPathfinder(is_walkable=walkable)
        path = pathfinder.find_path((0, 0), (4, 0))
        # Should fallback to closest or empty
        assert (4, 0) not in path
