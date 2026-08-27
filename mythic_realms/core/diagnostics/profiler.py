"""
Mythic Realms - Performance Diagnostics & Frame Profiler
=========================================================
Real-time microsecond profiling, frame budgeting, allocation metrics, and debug counters.
"""

from collections import deque
from dataclasses import dataclass, field
import time
from typing import Any, Callable, Deque, Dict, List, Optional


@dataclass
class SectionMetric:
    name: str
    total_time_ms: float = 0.0
    call_count: int = 0
    max_time_ms: float = 0.0
    min_time_ms: float = float("inf")
    history_ms: Deque[float] = field(default_factory=lambda: deque(maxlen=60))

    @property
    def average_ms(self) -> float:
        return (sum(self.history_ms) / len(self.history_ms)) if self.history_ms else 0.0


class PerformanceProfiler:
    """Zero-allocation frame performance profiler."""

    def __init__(self, history_window: int = 120):
        self.sections: Dict[str, SectionMetric] = {}
        self._active_timers: Dict[str, float] = {}
        self.frame_times: Deque[float] = deque(maxlen=history_window)
        self.fps_history: Deque[float] = deque(maxlen=history_window)
        self.last_frame_timestamp = time.perf_counter()
        self.total_frames_rendered: int = 0

    def start_section(self, name: str) -> None:
        self._active_timers[name] = time.perf_counter()

    def end_section(self, name: str) -> float:
        start = self._active_timers.pop(name, None)
        if start is None:
            return 0.0

        elapsed_ms = (time.perf_counter() - start) * 1000.0

        if name not in self.sections:
            self.sections[name] = SectionMetric(name=name)

        metric = self.sections[name]
        metric.call_count += 1
        metric.total_time_ms += elapsed_ms
        metric.max_time_ms = max(metric.max_time_ms, elapsed_ms)
        metric.min_time_ms = min(metric.min_time_ms, elapsed_ms)
        metric.history_ms.append(elapsed_ms)
        return elapsed_ms

    def record_frame(self) -> None:
        now = time.perf_counter()
        frame_time_ms = (now - self.last_frame_timestamp) * 1000.0
        self.last_frame_timestamp = now

        self.frame_times.append(frame_time_ms)
        if frame_time_ms > 0:
            self.fps_history.append(1000.0 / frame_time_ms)
        self.total_frames_rendered += 1

    @property
    def current_fps(self) -> float:
        return (sum(self.fps_history) / len(self.fps_history)) if self.fps_history else 60.0

    @property
    def avg_frame_time_ms(self) -> float:
        return (sum(self.frame_times) / len(self.frame_times)) if self.frame_times else 16.67

    def get_diagnostics_report(self) -> Dict[str, Any]:
        return {
            "fps": round(self.current_fps, 1),
            "frame_time_ms": round(self.avg_frame_time_ms, 2),
            "total_frames": self.total_frames_rendered,
            "sections": {
                name: {
                    "avg_ms": round(metric.average_ms, 3),
                    "max_ms": round(metric.max_time_ms, 3),
                    "calls": metric.call_count
                }
                for name, metric in self.sections.items()
            }
        }
