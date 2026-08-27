"""
Mythic Realms - UI Panel & Glassmorphism Containers
===================================================
Rounded background cards, frosted glass headers, and layout dividers.
"""

from typing import Any

from mythic_realms.ui.components.widget_base import UIWidget


class UIPanel(UIWidget):
    def __init__(
        self,
        x: float,
        y: float,
        width: float,
        height: float,
        bg_color_hex: str = "#1A2234",
        border_color_hex: str = "#00E5FF",
        border_width: float = 2.0,
        corner_radius: float = 8.0,
        title: str = ""
    ):
        super().__init__(x, y, width, height, "UIPanel")
        self.bg_color = bg_color_hex
        self.border_color = border_color_hex
        self.border_width = border_width
        self.corner_radius = corner_radius
        self.title = title

    def render(self, renderer: Any) -> None:
        if not self.is_visible:
            return
        # Render panel card
        super().render(renderer)
