"""
Mythic Realms - Dynamic Weather & Day/Night Progression
========================================================
Simulates 24-hour sun/moon progression, weather transitions, and hazard ticks.
"""

import random
from typing import Callable, Optional

from mythic_realms.world.environment import WeatherType
from mythic_realms.world.regions.region_catalogue import RegionDefinition, RegionHazard


class WeatherSystem:
    def __init__(self, day_duration_seconds: float = 600.0): # 10 minute full cycle
        self.day_duration_seconds = day_duration_seconds
        self.time_of_day_seconds = 180.0 # Starts at 07:12 AM
        self.current_weather = WeatherType.CLEAR
        self.weather_duration_timer = 120.0
        self.active_region: Optional[RegionDefinition] = None

    @property
    def current_hour(self) -> int:
        ratio = self.time_of_day_seconds / self.day_duration_seconds
        return int(ratio * 24) % 24

    @property
    def is_night(self) -> bool:
        h = self.current_hour
        return h < 6 or h >= 20

    def set_region(self, region_def: RegionDefinition) -> None:
        self.active_region = region_def
        self._roll_new_weather()

    def update(self, dt: float) -> Optional[str]:
        """Advance time and weather. Returns hazard warning string if active."""
        self.time_of_day_seconds = (self.time_of_day_seconds + dt) % self.day_duration_seconds
        self.weather_duration_timer -= dt

        if self.weather_duration_timer <= 0:
            self._roll_new_weather()

        # Check Environmental Hazard
        if self.active_region and self.active_region.hazard != RegionHazard.NONE:
            return f"HAZARD_{self.active_region.hazard.value}"

        return None

    def _roll_new_weather(self) -> None:
        if self.active_region and self.active_region.weather_pool:
            self.current_weather = random.choice(self.active_region.weather_pool)
        else:
            self.current_weather = WeatherType.CLEAR
        self.weather_duration_timer = random.uniform(90.0, 240.0)
