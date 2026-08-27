"""
Snake Game - High Scores & Leaderboard
======================================
JSON persistent score storage, top score rankings, and stats tracking.
"""

from dataclasses import asdict, dataclass
from datetime import datetime
import json
import os
from pathlib import Path
from typing import List, Optional


@dataclass
class ScoreEntry:
    player_name: str
    score: int
    length: int
    mode: str
    date_str: str = ""

    def __post_init__(self):
        if not self.date_str:
            self.date_str = datetime.now().strftime("%Y-%m-%d %H:%M")


class ScoreManager:
    def __init__(self, storage_path: str = "scores.json"):
        self.storage_path = Path(storage_path)
        self.high_scores: List[ScoreEntry] = []
        self.load()

    def load(self) -> None:
        if not self.storage_path.exists():
            # Seed default starter high scores
            self.high_scores = [
                ScoreEntry("Pythonista", 120, 16, "Classic"),
                ScoreEntry("RetroGamer", 90, 13, "Classic"),
                ScoreEntry("ArcadeMaster", 60, 10, "Classic"),
            ]
            self.save()
            return

        try:
            with open(self.storage_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.high_scores = [ScoreEntry(**item) for item in data]
        except Exception:
            self.high_scores = []

    def save(self) -> None:
        try:
            with open(self.storage_path, "w", encoding="utf-8") as f:
                json.dump([asdict(entry) for entry in self.high_scores], f, indent=2)
        except Exception:
            pass

    def add_score(self, player_name: str, score: int, length: int, mode: str) -> bool:
        """Add new score. Returns True if this is a new top high score."""
        entry = ScoreEntry(player_name, score, length, mode)
        is_top = (len(self.high_scores) == 0) or (score > self.high_scores[0].score)
        self.high_scores.append(entry)
        self.high_scores.sort(key=lambda s: s.score, reverse=True)
        self.high_scores = self.high_scores[:10] # Keep top 10
        self.save()
        return is_top

    def get_top_score(self, mode: Optional[str] = None) -> int:
        filtered = [s for s in self.high_scores if mode is None or s.mode.lower() == mode.lower()]
        return filtered[0].score if filtered else 0
