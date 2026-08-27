"""
Mythic Realms - Dynamic Environment & Day/Night Cycle
======================================================
World clock simulation (24h time-of-day), ambient darkness illumination,
and weather systems (Clear, Rain, Blizzard, Sandstorm, Void Mist).
"""

from dataclasses import dataclass
from enum import Enum, auto
import math
from typing import Optional


class WeatherType(str, Enum):
    CLEAR = "CLEAR"
    RAIN = "RAIN"
    THUNDERSTORM = "THUNDERSTORM"
    SNOW = "SNOW"
    BLIZZARD = "BLIZZARD"
    SANDSTORM = "SANDSTORM"
    VOID_MIST = "VOID_MIST"


@dataclass
class TimeOfDay:
    hour: int  # 0 to 23
    minute: int  # 0 to 59
    total_minutes: float

    @property
    def is_night(self) -> bool:
        return self.hour < 6 or self.hour >= 20

    @property
    def formatted(self) -> str:
        return f"{self.hour:02d}:{self.minute:02d}"


class WorldEnvironment:
    """Manages world time progression, weather state changes, and ambient darkness level."""
    def __init__(self, cycle_minutes: float = 20.0):
        self.cycle_minutes = cycle_minutes  # Real minutes for 24h game day
        self.time_seconds: float = 8.0 * 3600.0  # Starts at 08:00 AM
        self.current_weather: WeatherType = WeatherType.CLEAR
        self.weather_timer: float = 300.0  # Changes every 5 mins

    def update(self, dt: float) -> None:
        # Scale: real time dt -> game seconds
        # 1 real day cycle = cycle_minutes * 60 seconds
        time_scale = (24.0 * 3600.0) / (self.cycle_minutes * 60.0)
        self.time_seconds = (self.time_seconds + dt * time_scale) % (24.0 * 3600.0)

        # Weather timer
        self.weather_timer -= dt
        if self.weather_timer <= 0:
            self.weather_timer = 300.0
            # Ambient weather shift

    @property
    def current_time(self) -> TimeOfDay:
        total_game_mins = self.time_seconds / 60.0
        hour = int((total_game_mins // 60) % 24)
        minute = int(total_game_mins % 60)
        return TimeOfDay(hour=hour, minute=minute, total_minutes=total_game_mins)

    @property
    def ambient_light_level(self) -> float:
        """Returns 1.0 (Full daylight) to 0.15 (Deep night darkness)."""
        hour = self.time_seconds / 3600.0
        # Peak sunlight at 13:00 (1.0), darkest at 01:00 (0.15)
        # Cosine oscillation with 24h period
        t = (hour - 13.0) / 24.0 * 2.0 * math.pi
        light = 0.575 + 0.425 * math.cos(t)

        # Weather dimming
        if self.current_weather in (WeatherType.THUNDERSTORM, WeatherType.BLIZZARD, WeatherType.VOID_MIST):
            light *= 0.75
        elif self.current_weather == WeatherType.RAIN:
            light *= 0.88

        return max(0.15, min(1.0, light))
