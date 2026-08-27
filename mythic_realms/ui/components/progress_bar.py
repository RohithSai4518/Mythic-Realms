"""
Mythic Realms - Progress & Resource Bar UI Widgets
==================================================
Health, Mana, Stamina, Experience, and Boss HP meters with smooth animated fills.
"""

from typing import Any

from mythic_realms.ui.components.widget_base import UIWidget


class UIProgressBar(UIWidget):
    def __init__(
        self,
        x: float,
        y: float,
        width: float,
        height: float,
        fill_color_hex: str = "#FF3366",
        bg_color_hex: str = "#2A1820",
        label: str = "HP"
    ):
        super().__init__(x, y, width, height, "UIProgressBar")
        self.fill_color = fill_color_hex
        self.bg_color = bg_color_hex
        self.label = label
        self.current_value: float = 100.0
        self.max_value: float = 100.0
        self.animated_value: float = 100.0

    def set_value(self, current: float, maximum: float) -> None:
        self.current_value = max(0.0, current)
        self.max_value = max(1.0, maximum)

    @property
    def fill_ratio(self) -> float:
        return min(1.0, self.current_value / self.max_value)

    def update(self, dt: float) -> None:
        super().update(dt)
        # Smooth lerp animation
        self.animated_value += (self.current_value - self.animated_value) * min(1.0, 10.0 * dt)

    def render(self, renderer: Any) -> None:
        if not self.is_visible:
            return
        super().render(renderer)
