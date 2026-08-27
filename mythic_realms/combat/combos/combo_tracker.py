"""
Mythic Realms - Combo Chain Evaluator
=====================================
Multi-hit chain tracking: Light-Light-Heavy finisher combo multipliers.
"""

from typing import List, Optional


class ComboTracker:
    def __init__(self, reset_timeout: float = 1.8):
        self.combo_count: int = 0
        self.reset_timeout: float = reset_timeout
        self.timer: float = 0.0
        self.chain_history: List[str] = []

    @property
    def current_multiplier(self) -> float:
        """Damage multiplier scaling with active combo streak (1.0x to 2.5x)."""
        return min(2.5, 1.0 + (self.combo_count * 0.15))

    def record_hit(self, attack_id: str) -> float:
        self.combo_count += 1
        self.timer = self.reset_timeout
        self.chain_history.append(attack_id)
        if len(self.chain_history) > 10:
            self.chain_history.pop(0)
        return self.current_multiplier

    def is_finisher_ready(self) -> bool:
        return self.combo_count >= 3

    def reset(self) -> None:
        self.combo_count = 0
        self.timer = 0.0
        self.chain_history.clear()

    def update(self, dt: float) -> None:
        if self.combo_count > 0:
            self.timer -= dt
            if self.timer <= 0:
                self.reset()
