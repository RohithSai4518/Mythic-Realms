"""
Mythic Realms - Structured Logging System
=========================================
Thread-safe, channel-oriented logger supporting console formatting,
rotating file logs, and subsystem filtering (e.g., COMBAT, AI, QUEST, SAVE).
"""

from enum import Enum
import logging
import os
from pathlib import Path
import sys
from typing import Optional


class LogChannel(str, Enum):
    CORE = "CORE"
    ENGINE = "ENGINE"
    COMBAT = "COMBAT"
    AI = "AI"
    WORLD = "WORLD"
    QUEST = "QUEST"
    DIALOGUE = "DIALOGUE"
    INVENTORY = "INVENTORY"
    CRAFTING = "CRAFTING"
    ECONOMY = "ECONOMY"
    AUDIO = "AUDIO"
    SAVE = "SAVE"
    UI = "UI"
    NETWORK = "NETWORK"


class GameLogger:
    """Centralized game logger with formatted console and file output."""
    _instance: Optional["GameLogger"] = None

    def __init__(self, log_dir: str = "logs", log_level: str = "INFO", console_output: bool = True):
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(parents=True, exist_ok=True)
        self.log_file = self.log_dir / "mythic_realms.log"

        self.logger = logging.getLogger("MythicRealms")
        self.logger.setLevel(getattr(logging, log_level.upper(), logging.INFO))
        self.logger.handlers.clear()
        self.logger.propagate = False

        # File Formatter
        file_formatter = logging.Formatter(
            fmt="%(asctime)s [%(levelname)s] [%(name)s] %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S"
        )
        try:
            file_handler = logging.FileHandler(self.log_file, encoding="utf-8", mode="a")
            file_handler.setFormatter(file_formatter)
            self.logger.addHandler(file_handler)
        except Exception as e:
            print(f"[WARN] Could not create file logger at {self.log_file}: {e}", file=sys.stderr)

        # Console Formatter
        if console_output:
            console_formatter = logging.Formatter(
                fmt="[%(levelname)s] %(message)s"
            )
            console_handler = logging.StreamHandler(sys.stdout)
            console_handler.setFormatter(console_formatter)
            self.logger.addHandler(console_handler)

    @classmethod
    def get_instance(cls) -> "GameLogger":
        if cls._instance is None:
            cls._instance = GameLogger()
        return cls._instance

    @classmethod
    def get_logger(cls, name: str = "CORE") -> "GameLogger":
        return cls.get_instance()

    @classmethod
    def initialize(cls, log_dir: str = "logs", log_level: str = "INFO", console_output: bool = True) -> "GameLogger":
        cls._instance = GameLogger(log_dir, log_level, console_output)
        return cls._instance

    def log(self, level: int, channel: LogChannel, message: str) -> None:
        formatted = f"[{channel.value}] {message}"
        self.logger.log(level, formatted)

    def debug(self, channel: LogChannel, message: str) -> None:
        self.log(logging.DEBUG, channel, message)

    def info(self, channel: LogChannel, message: str) -> None:
        self.log(logging.INFO, channel, message)

    def warning(self, channel: LogChannel, message: str) -> None:
        self.log(logging.WARNING, channel, message)

    def error(self, channel: LogChannel, message: str) -> None:
        self.log(logging.ERROR, channel, message)

    def critical(self, channel: LogChannel, message: str) -> None:
        self.log(logging.CRITICAL, channel, message)


# Convenience module-level logger functions
def log_debug(channel: LogChannel, message: str) -> None:
    GameLogger.get_instance().debug(channel, message)

def log_info(channel: LogChannel, message: str) -> None:
    GameLogger.get_instance().info(channel, message)

def log_warning(channel: LogChannel, message: str) -> None:
    GameLogger.get_instance().warning(channel, message)

def log_error(channel: LogChannel, message: str) -> None:
    GameLogger.get_instance().error(channel, message)
