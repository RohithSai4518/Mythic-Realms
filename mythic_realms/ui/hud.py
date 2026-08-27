"""
Mythic Realms - Heads-Up Display (HUD)
======================================
Renders health, stamina, mana gauges, level badges, hotbar cooldowns,
mini-map radar, and active quest tracker on top of the world view.
"""

from dataclasses import dataclass
from typing import Optional

from mythic_realms.combat.combat_manager import CombatManager
from mythic_realms.entities.stats import StatType
from mythic_realms.player.player import Player
from mythic_realms.quests.quest_log import QuestLog
from mythic_realms.world.world import World


class GameHUD:
    """Calculates and renders player status HUD elements."""
    def __init__(self, player: Player, quest_log: QuestLog, world: World, combat_mgr: CombatManager):
        self.player = player
        self.quest_log = quest_log
        self.world = world
        self.combat_mgr = combat_mgr

    def get_hud_state(self) -> dict:
        """Export instantaneous HUD data for renderers."""
        stats = self.player.stats
        max_hp = stats.get_stat(StatType.MAX_HEALTH)
        max_stm = stats.get_stat(StatType.MAX_STAMINA)
        max_mp = stats.get_stat(StatType.MAX_MANA)

        # Tracked Quest
        tracked_quest = None
        if self.quest_log.tracked_quest_id:
            q = self.quest_log.get_active_quest(self.quest_log.tracked_quest_id)
            if q and q.current_stage:
                tracked_quest = {
                    "title": q.title,
                    "stage": q.current_stage.stage_description,
                    "objectives": [
                        {"desc": obj.description, "cur": obj.current_count, "tgt": obj.target_count, "done": obj.is_completed}
                        for obj in q.current_stage.objectives
                    ]
                }

        # Hotbar cooldowns
        hotbar_info = []
        for ability_id in self.player.hotbar_slots:
            rem_cd = self.combat_mgr.get_remaining_cooldown(self.player.id, ability_id)
            hotbar_info.append({"ability_id": ability_id, "cooldown": rem_cd, "ready": rem_cd <= 0})

        return {
            "health": {"current": stats.current_health, "max": max_hp, "ratio": stats.current_health / max(1.0, max_hp)},
            "stamina": {"current": stats.current_stamina, "max": max_stm, "ratio": stats.current_stamina / max(1.0, max_stm)},
            "mana": {"current": stats.current_mana, "max": max_mp, "ratio": stats.current_mana / max(1.0, max_mp)},
            "level": self.player.progression.level,
            "xp_ratio": self.player.progression.xp_progress_fraction,
            "region_name": self.world.active_region.name,
            "time_str": self.world.environment.current_time.formatted,
            "tracked_quest": tracked_quest,
            "hotbar": hotbar_info,
        }
