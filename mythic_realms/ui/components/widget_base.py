"""
Mythic Realms - Visual Canvas UI Widget Hierarchy
=================================================
Core UI Component base classes, event bubbling, layouts, and clipping boxes.
"""

from abc import ABC, abstractmethod
from typing import Any, Callable, List, Optional

from mythic_realms.math_2d.rect import Rect
from mythic_realms.math_2d.vector2 import Vector2


class UIWidget(ABC):
    def __init__(self, x: float, y: float, width: float, height: float, name: str = "Widget"):
        self.bounds = Rect(x, y, width, height)
        self.name = name
        self.is_visible = True
        self.is_enabled = True
        self.is_hovered = False
        self.is_focused = False
        self.parent: Optional["UIWidget"] = None
        self.children: List["UIWidget"] = []

    def add_child(self, child: "UIWidget") -> "UIWidget":
        child.parent = self
        self.children.append(child)
        return child

    def remove_child(self, child: "UIWidget") -> None:
        if child in self.children:
            self.children.remove(child)
            child.parent = None

    def contains_point(self, pt: Vector2) -> bool:
        return self.bounds.contains_point(pt)

    def handle_mouse_move(self, pt: Vector2) -> bool:
        if not self.is_visible or not self.is_enabled:
            return False
        self.is_hovered = self.contains_point(pt)
        for child in self.children:
            child.handle_mouse_move(pt)
        return self.is_hovered

    def handle_mouse_click(self, pt: Vector2) -> bool:
        if not self.is_visible or not self.is_enabled or not self.contains_point(pt):
            return False
        for child in reversed(self.children):
            if child.handle_mouse_click(pt):
                return True
        return self.on_click(pt)

    def on_click(self, pt: Vector2) -> bool:
        return False

    def update(self, dt: float) -> None:
        if not self.is_visible:
            return
        for child in self.children:
            child.update(dt)

    @abstractmethod
    def render(self, renderer: Any) -> None:
        if not self.is_visible:
            return
        for child in self.children:
            child.render(renderer)
