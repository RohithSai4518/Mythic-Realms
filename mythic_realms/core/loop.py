"""
Mythic Realms - Deterministic Fixed-Timestep Game Loop
======================================================
Implements semi-fixed accumulator loop pattern ("Fix Your Timestep")
ensuring repeatable, physics-grade 60 TPS simulation independent of
monitor refresh rate or rendering speed, with spiral-of-death capping.
"""

from dataclasses import dataclass
import time
from typing import Callable, Optional


@dataclass
class LoopMetrics:
    fps: float = 0.0
    tps: float = 0.0
    total_ticks: int = 0
    total_frames: int = 0
    running_time: float = 0.0
    average_frame_time_ms: float = 0.0


class GameLoop:
    """Fixed-timestep simulation loop with rendering interpolation support."""
    def __init__(
        self,
        update_callback: Callable[[float], None],
        render_callback: Optional[Callable[[float], None]] = None,
        target_tps: int = 60,
        target_fps: int = 60,
        max_accumulated_seconds: float = 0.25
    ):
        self.update_callback = update_callback
        self.render_callback = render_callback
        self.target_tps = target_tps
        self.target_fps = target_fps
        self.fixed_dt = 1.0 / target_tps
        self.target_frame_time = 1.0 / target_fps if target_fps > 0 else 0.0
        self.max_accumulated_seconds = max_accumulated_seconds

        self.is_running = False
        self.is_paused = False
        self.metrics = LoopMetrics()

        self._accumulator = 0.0
        self._last_time = 0.0
        self._fps_counter = 0
        self._tps_counter = 0
        self._last_fps_update = 0.0
        self._frame_times = []

    def start(self) -> None:
        """Start execution of the game loop."""
        self.is_running = True
        self._last_time = time.perf_counter()
        self._last_fps_update = self._last_time
        self._accumulator = 0.0

    def stop(self) -> None:
        """Signal the game loop to terminate cleanly."""
        self.is_running = False

    def pause(self) -> None:
        self.is_paused = True

    def resume(self) -> None:
        self.is_paused = False
        self._last_time = time.perf_counter()

    def step_fixed_ticks(self, count: int = 1) -> None:
        """Execute exact number of simulation ticks (for testing and benchmarks)."""
        for _ in range(count):
            self.update_callback(self.fixed_dt)
            self.metrics.total_ticks += 1
            self.metrics.running_time += self.fixed_dt

    def tick_frame(self) -> float:
        """
        Execute one iteration of the frame loop:
        1. Accumulates real elapsed time.
        2. Consumes fixed_dt chunks via update_callback.
        3. Computes interpolation alpha (0.0 to 1.0).
        4. Invokes render_callback with interpolation alpha.
        Returns: elapsed real seconds in frame.
        """
        if not self.is_running:
            return 0.0

        current_time = time.perf_counter()
        frame_time = current_time - self._last_time
        self._last_time = current_time

        # Prevent spiral-of-death on large lag spikes / breakpoints
        if frame_time > self.max_accumulated_seconds:
            frame_time = self.max_accumulated_seconds

        self._frame_times.append(frame_time)
        if len(self._frame_times) > 60:
            self._frame_times.pop(0)

        if not self.is_paused:
            self._accumulator += frame_time

            while self._accumulator >= self.fixed_dt:
                self.update_callback(self.fixed_dt)
                self.metrics.total_ticks += 1
                self._tps_counter += 1
                self.metrics.running_time += self.fixed_dt
                self._accumulator -= self.fixed_dt

        # Interpolation factor for smooth rendering between simulation states
        alpha = self._accumulator / self.fixed_dt if self.fixed_dt > 0 else 1.0

        if self.render_callback:
            self.render_callback(alpha)
            self.metrics.total_frames += 1
            self._fps_counter += 1

        # Periodic FPS/TPS Metrics calculation (every 1.0 sec)
        if current_time - self._last_fps_update >= 1.0:
            elapsed = current_time - self._last_fps_update
            self.metrics.fps = self._fps_counter / elapsed
            self.metrics.tps = self._tps_counter / elapsed
            self._fps_counter = 0
            self._tps_counter = 0
            self._last_fps_update = current_time
            if self._frame_times:
                self.metrics.average_frame_time_ms = (sum(self._frame_times) / len(self._frame_times)) * 1000.0

        # Frame rate limiter if target_fps is set
        if self.target_frame_time > 0:
            time_spent = time.perf_counter() - current_time
            sleep_needed = self.target_frame_time - time_spent
            if sleep_needed > 0.001:
                time.sleep(sleep_needed)

        return frame_time
