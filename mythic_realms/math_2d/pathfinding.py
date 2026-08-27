"""
Mythic Realms - A* Pathfinding Engine
=====================================
Optimized 2D grid pathfinder supporting 8-directional diagonal movement,
variable terrain traversal weights, corner-cutting prevention, path smoothing,
and fallback to closest reachable tile when target is blocked.
"""

from dataclasses import dataclass, field
import heapq
import math
from typing import Callable, Dict, List, Optional, Set, Tuple

from mythic_realms.math_2d.vector2 import Vector2


@dataclass(order=True)
class PathNode:
    priority: float
    coord: Tuple[int, int] = field(compare=False)
    g_cost: float = field(compare=False)
    parent: Optional[Tuple[int, int]] = field(compare=False, default=None)


class Heuristic:
    @staticmethod
    def manhattan(a: Tuple[int, int], b: Tuple[int, int]) -> float:
        return abs(a[0] - b[0]) + abs(a[1] - b[1])

    @staticmethod
    def euclidean(a: Tuple[int, int], b: Tuple[int, int]) -> float:
        return math.hypot(a[0] - b[0], a[1] - b[1])

    @staticmethod
    def diagonal(a: Tuple[int, int], b: Tuple[int, int]) -> float:
        dx = abs(a[0] - b[0])
        dy = abs(a[1] - b[1])
        # D = 1.0, D2 = sqrt(2) approx 1.41421356
        return 1.0 * (dx + dy) + (1.41421356 - 2.0) * min(dx, dy)


class AStarPathfinder:
    """A* Pathfinding solver operating on arbitrary grid dimensions and cost maps."""
    def __init__(
        self,
        is_walkable: Callable[[int, int], bool],
        get_cost: Optional[Callable[[int, int], float]] = None,
        allow_diagonals: bool = True,
        prevent_corner_cutting: bool = True
    ):
        self.is_walkable = is_walkable
        self.get_cost = get_cost or (lambda x, y: 1.0)
        self.allow_diagonals = allow_diagonals
        self.prevent_corner_cutting = prevent_corner_cutting

    def find_path(
        self,
        start: Tuple[int, int],
        goal: Tuple[int, int],
        max_iterations: int = 2000
    ) -> List[Tuple[int, int]]:
        """
        Find shortest path from start to goal grid coordinates.
        Returns list of (x, y) tuples from start to goal, or empty list if no path exists.
        """
        if start == goal:
            return [start]

        if not self.is_walkable(start[0], start[1]):
            return []

        # If goal is unwalkable, find closest walkable adjacent tile
        target_goal = goal
        if not self.is_walkable(goal[0], goal[1]):
            target_goal = self._find_nearest_walkable(goal, start)
            if not target_goal:
                return []

        open_set: List[PathNode] = []
        heapq.heappush(open_set, PathNode(priority=0.0, coord=start, g_cost=0.0, parent=None))

        g_costs: Dict[Tuple[int, int], float] = {start: 0.0}
        parents: Dict[Tuple[int, int], Tuple[int, int]] = {}
        closed_set: Set[Tuple[int, int]] = set()

        closest_node = start
        closest_distance = Heuristic.diagonal(start, target_goal)
        iterations = 0

        while open_set and iterations < max_iterations:
            iterations += 1
            current = heapq.heappop(open_set)

            if current.coord in closed_set:
                continue

            closed_set.add(current.coord)

            # Track closest reachable node for fallback
            dist = Heuristic.diagonal(current.coord, target_goal)
            if dist < closest_distance:
                closest_distance = dist
                closest_node = current.coord

            if current.coord == target_goal:
                return self._reconstruct_path(parents, current.coord)

            for neighbor, step_cost in self._get_neighbors(current.coord):
                if neighbor in closed_set:
                    continue

                terrain_cost = self.get_cost(neighbor[0], neighbor[1])
                tentative_g = current.g_cost + step_cost * terrain_cost

                if neighbor not in g_costs or tentative_g < g_costs[neighbor]:
                    g_costs[neighbor] = tentative_g
                    parents[neighbor] = current.coord
                    h = Heuristic.diagonal(neighbor, target_goal)
                    f_cost = tentative_g + h
                    heapq.heappush(
                        open_set,
                        PathNode(priority=f_cost, coord=neighbor, g_cost=tentative_g, parent=current.coord)
                    )

        # If strict path to goal failed, fallback to closest reachable tile
        if closest_node != start and closest_node in parents:
            return self._reconstruct_path(parents, closest_node)

        return []

    def _get_neighbors(self, coord: Tuple[int, int]) -> List[Tuple[Tuple[int, int], float]]:
        cx, cy = coord
        neighbors = []

        # 4 Cardinal directions
        cardinals = [
            ((cx + 1, cy), 1.0),
            ((cx - 1, cy), 1.0),
            ((cx, cy + 1), 1.0),
            ((cx, cy - 1), 1.0),
        ]

        for n_coord, cost in cardinals:
            if self.is_walkable(n_coord[0], n_coord[1]):
                neighbors.append((n_coord, cost))

        if not self.allow_diagonals:
            return neighbors

        # 4 Diagonals
        diagonals = [
            ((cx + 1, cy + 1), 1.41421356, (cx + 1, cy), (cx, cy + 1)),
            ((cx - 1, cy + 1), 1.41421356, (cx - 1, cy), (cx, cy + 1)),
            ((cx + 1, cy - 1), 1.41421356, (cx + 1, cy), (cx, cy - 1)),
            ((cx - 1, cy - 1), 1.41421356, (cx - 1, cy), (cx, cy - 1)),
        ]

        for d_coord, cost, adj1, adj2 in diagonals:
            if not self.is_walkable(d_coord[0], d_coord[1]):
                continue

            if self.prevent_corner_cutting:
                # Both adjacent cardinals must be walkable to pass diagonal corner
                if not self.is_walkable(adj1[0], adj1[1]) or not self.is_walkable(adj2[0], adj2[1]):
                    continue

            neighbors.append((d_coord, cost))

        return neighbors

    def _reconstruct_path(
        self,
        parents: Dict[Tuple[int, int], Tuple[int, int]],
        current: Tuple[int, int]
    ) -> List[Tuple[int, int]]:
        path = [current]
        while current in parents:
            current = parents[current]
            path.append(current)
        path.reverse()
        return path

    def _find_nearest_walkable(
        self,
        target: Tuple[int, int],
        source: Tuple[int, int]
    ) -> Optional[Tuple[int, int]]:
        best_coord = None
        best_dist = float("inf")

        for dx in range(-3, 4):
            for dy in range(-3, 4):
                nx, ny = target[0] + dx, target[1] + dy
                if self.is_walkable(nx, ny):
                    dist_to_src = math.hypot(nx - source[0], ny - source[1])
                    if dist_to_src < best_dist:
                        best_dist = dist_to_src
                        best_coord = (nx, ny)

        return best_coord

    def smooth_path(self, path: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
        """String-pulling path simplification removing collinear redundant waypoints."""
        if len(path) <= 2:
            return path

        smoothed = [path[0]]
        i = 0
        while i < len(path) - 1:
            furthest = i + 1
            for j in range(len(path) - 1, i, -1):
                if self._line_of_sight(path[i], path[j]):
                    furthest = j
                    break
            smoothed.append(path[furthest])
            i = furthest

        return smoothed

    def _line_of_sight(self, p1: Tuple[int, int], p2: Tuple[int, int]) -> bool:
        """Bresenham ray check on grid to determine clear line-of-sight."""
        x0, y0 = p1
        x1, y1 = p2
        dx = abs(x1 - x0)
        dy = abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = dx - dy

        while True:
            if not self.is_walkable(x0, y0):
                return False
            if x0 == x1 and y0 == y1:
                break
            e2 = 2 * err
            if e2 > -dy:
                err -= dy
                x0 += sx
            if e2 < dx:
                err += dx
                y0 += sy

        return True
