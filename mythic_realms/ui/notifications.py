"""
Mythic Realms - Screen Notifications & Toast Banners
====================================================
Animated banners for level ups, quest achievements, and discovery alerts.
"""

from dataclasses import dataclass, field
from typing import List


@dataclass
class ToastNotification:
    title: str
    message: str
    color_hex: str = "#FFD700"
    duration: float = 3.5
    time_alive: float = 0.0

    @property
    def is_expired(self) -> bool:
        return self.time_alive >= self.duration


class NotificationManager:
    """Manages queue of active screen toast banners."""
    def __init__(self):
        self.toasts: List[ToastNotification] = []

    def add_toast(self, title: str, message: str, color_hex: str = "#FFD700") -> None:
        self.toasts.append(ToastNotification(title=title, message=message, color_hex=color_hex))

    def update(self, dt: float) -> None:
        for t in self.toasts:
            t.time_alive += dt
        self.toasts = [t for t in self.toasts if not t.is_expired]
