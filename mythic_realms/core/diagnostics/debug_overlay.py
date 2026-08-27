"""
Mythic Realms - Visual Debug Overlay
====================================
On-screen debug visualization for entity hitboxes, spatial hash grid boundaries,
A* pathfinding nodes, AI vision cones, and performance graphs.
"""

from typing import Any, List, Optional

from mythic_realms.core.diagnostics.profiler import PerformanceProfiler
from mythic_realms.math_2d.rect import Rect
from mythic_realms.math_2d.vector2 import Vector2


class DebugOverlay:
    def __init__(self, profiler: PerformanceProfiler):
        self.profiler = profiler
        self.show_fps: bool = True
        self.show_hitboxes: bool = False
        self.show_spatial_grid: bool = False
        self.show_ai_vision: bool = False
        self.show_pathfinding: bool = False
        self.custom_debug_strings: List[str] = []

    def toggle(self, flag_name: str) -> None:
        if hasattr(self, flag_name):
            setattr(self, flag_name, not getattr(self, flag_name))

    def add_debug_text(self, text: str) -> None:
        self.custom_debug_strings.append(text)

    def clear_text(self) -> None:
        self.custom_debug_strings.clear()

    def get_overlay_lines(self) -> List[str]:
        lines = []
        if self.show_fps:
            lines.append(f"FPS: {self.profiler.current_fps:.1f} ({self.profiler.avg_frame_time_ms:.2f} ms)")

        for name, metric in self.profiler.sections.items():
            lines.append(f" • {name:<12}: {metric.average_ms:.2f} ms")

        lines.extend(self.custom_debug_strings)
        return lines
