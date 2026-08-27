"""
Mythic Realms - Menu & Modal System
===================================
Main Menu, Pause Screen, Settings Modal, Game Over, and Keybindings.
"""

from enum import Enum, auto
from typing import Callable, Dict, List, Optional


class MenuState(str, Enum):
    CLOSED = "CLOSED"
    MAIN_MENU = "MAIN_MENU"
    PAUSE_MENU = "PAUSE_MENU"
    SETTINGS = "SETTINGS"
    SAVE_LOAD = "SAVE_LOAD"
    INVENTORY = "INVENTORY"
    QUEST_JOURNAL = "QUEST_JOURNAL"
    SKILL_TREE = "SKILL_TREE"
    GAME_OVER = "GAME_OVER"


class MenuManager:
    """Manages active modal UI overlays and input focus."""
    def __init__(self):
        self.current_state: MenuState = MenuState.MAIN_MENU
        self.previous_state: MenuState = MenuState.CLOSED
        self.selected_index: int = 0

    def open_menu(self, state: MenuState) -> None:
        self.previous_state = self.current_state
        self.current_state = state
        self.selected_index = 0

    def close_menu(self) -> None:
        self.current_state = MenuState.CLOSED
        self.selected_index = 0

    def toggle_menu(self, state: MenuState) -> None:
        if self.current_state == state:
            self.close_menu()
        else:
            self.open_menu(state)

    @property
    def is_menu_open(self) -> bool:
        return self.current_state != MenuState.CLOSED
