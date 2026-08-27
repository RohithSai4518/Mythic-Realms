"""
Mythic Realms - AI Tactical Behaviors
=====================================
Specialized AI steering: Swarm pack encirclement, Ranged kiting, and Healer support.
"""

import math
from typing import List, Optional

from mythic_realms.entities.character import Character
from mythic_realms.math_2d.vector2 import Vector2


class SwarmTactics:
    @staticmethod
    def calculate_surround_position(
        pack_index: int,
        total_pack_size: int,
        target_pos: Vector2,
        surround_radius: float = 65.0
    ) -> Vector2:
        """Distribute pack members evenly in a ring around target."""
        angle = (2.0 * math.pi / max(1, total_pack_size)) * pack_index
        offset = Vector2(math.cos(angle) * surround_radius, math.sin(angle) * surround_radius)
        return target_pos + offset


class KitingTactics:
    @staticmethod
    def calculate_kite_velocity(
        enemy_pos: Vector2,
        player_pos: Vector2,
        preferred_range: float = 180.0,
        speed: float = 160.0
    ) -> Vector2:
        """Back away if player is too close; move in if player is out of range."""
        dist = enemy_pos.distance_to(player_pos)
        to_player = player_pos - enemy_pos

        if dist < preferred_range - 30.0:
            # Back away!
            return (-to_player).normalized() * speed
        elif dist > preferred_range + 40.0:
            # Approach
            return to_player.normalized() * speed
        else:
            # Strafe sideways
            strafe_dir = Vector2(-to_player.y, to_player.x).normalized()
            return strafe_dir * (speed * 0.7)


class SupportTactics:
    @staticmethod
    def find_lowest_hp_ally(allies: List[Character]) -> Optional[Character]:
        lowest = None
        lowest_ratio = 1.0
        for ally in allies:
            if not ally.is_alive:
                continue
            max_hp = ally.stats.get_stat(ally.stats.base_stats.get(None, 100)) # type: ignore
            ratio = ally.stats.current_health / max(1.0, max_hp)
            if ratio < lowest_ratio:
                lowest_ratio = ratio
                lowest = ally
        return lowest if lowest_ratio < 0.7 else None
