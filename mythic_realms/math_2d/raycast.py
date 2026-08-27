"""
Mythic Realms - 2D Continuous Raycasting & Line-of-Sight
========================================================
Raycast algorithms for projectile hit detection, field of view,
and geometry line-segment intersections.
"""

from dataclasses import dataclass
import math
from typing import List, Optional, Tuple

from mythic_realms.math_2d.rect import Rect
from mythic_realms.math_2d.vector2 import Vector2


@dataclass(slots=True)
class RaycastHit2D:
    point: Vector2
    normal: Vector2
    distance: float
    fraction: float
    target: Optional[object] = None


class Raycast2D:
    @staticmethod
    def ray_vs_segment(
        ray_origin: Vector2,
        ray_direction: Vector2,
        max_distance: float,
        seg_start: Vector2,
        seg_end: Vector2
    ) -> Optional[RaycastHit2D]:
        """Compute intersection between a ray and a 2D line segment."""
        dir_norm = ray_direction.normalized()
        p = ray_origin
        r = dir_norm * max_distance
        q = seg_start
        s = seg_end - seg_start

        r_cross_s = r.cross(s)
        q_minus_p = q - p
        q_minus_p_cross_r = q_minus_p.cross(r)

        # Collinear or parallel
        if abs(r_cross_s) < 1e-9:
            return None

        t = q_minus_p.cross(s) / r_cross_s
        u = q_minus_p_cross_r / r_cross_s

        if 0.0 <= t <= 1.0 and 0.0 <= u <= 1.0:
            hit_point = p + r * t
            hit_dist = t * max_distance
            # Segment normal vector (perpendicular to segment)
            seg_vec = seg_end - seg_start
            normal = Vector2(-seg_vec.y, seg_vec.x).normalized()
            # Ensure normal points back toward ray origin
            if normal.dot(dir_norm) > 0:
                normal = -normal

            return RaycastHit2D(
                point=hit_point,
                normal=normal,
                distance=hit_dist,
                fraction=t
            )

        return None

    @staticmethod
    def ray_vs_rect(
        ray_origin: Vector2,
        ray_direction: Vector2,
        max_distance: float,
        rect: Rect
    ) -> Optional[RaycastHit2D]:
        """Compute ray vs AABB intersection using Liang-Barsky / slab method."""
        dir_norm = ray_direction.normalized()
        dx = dir_norm.x
        dy = dir_norm.y

        # Handle axis-aligned rays
        inv_dx = 1.0 / dx if dx != 0 else (1e12 if dx >= 0 else -1e12)
        inv_dy = 1.0 / dy if dy != 0 else (1e12 if dy >= 0 else -1e12)

        tx1 = (rect.left - ray_origin.x) * inv_dx
        tx2 = (rect.right - ray_origin.x) * inv_dx
        tmin_x = min(tx1, tx2)
        tmax_x = max(tx1, tx2)

        ty1 = (rect.top - ray_origin.y) * inv_dy
        ty2 = (rect.bottom - ray_origin.y) * inv_dy
        tmin_y = min(ty1, ty2)
        tmax_y = max(ty1, ty2)

        tmin = max(tmin_x, tmin_y)
        tmax = min(tmax_x, tmax_y)

        # No intersection or behind ray
        if tmax < 0 or tmin > tmax:
            return None

        # Determine if hit is within max distance
        hit_dist = tmin if tmin >= 0 else tmax
        if hit_dist < 0 or hit_dist > max_distance:
            return None

        hit_point = ray_origin + dir_norm * hit_dist

        # Compute surface normal
        normal = Vector2.zero()
        epsilon = 1e-4
        if abs(hit_point.x - rect.left) < epsilon:
            normal = Vector2(-1.0, 0.0)
        elif abs(hit_point.x - rect.right) < epsilon:
            normal = Vector2(1.0, 0.0)
        elif abs(hit_point.y - rect.top) < epsilon:
            normal = Vector2(0.0, -1.0)
        elif abs(hit_point.y - rect.bottom) < epsilon:
            normal = Vector2(0.0, 1.0)

        return RaycastHit2D(
            point=hit_point,
            normal=normal,
            distance=hit_dist,
            fraction=hit_dist / max_distance if max_distance > 0 else 0.0
        )
