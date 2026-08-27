"""
Mythic Realms - Branching Talent & Skill Tree
=============================================
Provides 4 specialized skill trees (Warrior, Rogue, Mystic, Survivalist)
featuring tier prerequisites, passive bonuses, and active ability unlocks.
"""

from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Dict, List, Optional, Set

from mythic_realms.entities.stats import CharacterStats, StatModifier, StatType


class SkillCategory(str, Enum):
    WARRIOR = "WARRIOR"       # Melee damage, armor, cleave, battle roar
    ROGUE = "ROGUE"           # Critical strike, attack speed, dodge roll, shadow step
    MYSTIC = "MYSTIC"         # Elemental spells, mana regen, cooldown reduction, arcane shield
    SURVIVALIST = "SURVIVALIST" # Health regen, gathering yield, resistances, movement


class SkillType(str, Enum):
    PASSIVE = "PASSIVE"
    ACTIVE = "ACTIVE"


@dataclass
class SkillNode:
    id: str
    name: str
    category: SkillCategory
    skill_type: SkillType
    tier: int  # 1 to 5
    max_rank: int
    current_rank: int = 0
    description: str = ""
    prerequisites: List[str] = field(default_factory=list)
    stat_modifiers_per_rank: List[StatModifier] = field(default_factory=list)
    active_ability_id: Optional[str] = None

    @property
    def is_maxed(self) -> bool:
        return self.current_rank >= self.max_rank

    @property
    def is_unlocked(self) -> bool:
        return self.current_rank > 0


class SkillTreeManager:
    """Manages all 4 skill branches, talent points, and unlocks for the player."""
    def __init__(self, stats: CharacterStats):
        self.stats = stats
        self.skills: Dict[str, SkillNode] = {}
        self._init_skills()

    def _init_skills(self) -> None:
        nodes = [
            # --- WARRIOR BRANCH ---
            SkillNode(
                id="warrior_iron_skin",
                name="Iron Skin",
                category=SkillCategory.WARRIOR,
                skill_type=SkillType.PASSIVE,
                tier=1,
                max_rank=5,
                description="Increases Physical Defense by 3 per rank.",
                stat_modifiers_per_rank=[
                    StatModifier(source="iron_skin", stat_type=StatType.PHYSICAL_DEFENSE, flat_bonus=3.0)
                ]
            ),
            SkillNode(
                id="warrior_heavy_strike",
                name="Heavy Strike",
                category=SkillCategory.WARRIOR,
                skill_type=SkillType.ACTIVE,
                tier=1,
                max_rank=3,
                description="Unlocks a devastating overhead melee smash dealing 180% damage.",
                active_ability_id="heavy_strike"
            ),
            SkillNode(
                id="warrior_cleave",
                name="Whirlwind Cleave",
                category=SkillCategory.WARRIOR,
                skill_type=SkillType.ACTIVE,
                tier=2,
                max_rank=3,
                prerequisites=["warrior_heavy_strike"],
                description="Spins weapon in a 360 degree arc hitting all nearby enemies.",
                active_ability_id="whirlwind_cleave"
            ),
            SkillNode(
                id="warrior_unbreakable",
                name="Unbreakable Will",
                category=SkillCategory.WARRIOR,
                skill_type=SkillType.PASSIVE,
                tier=3,
                max_rank=3,
                prerequisites=["warrior_iron_skin"],
                description="Increases Max Health by 10% per rank.",
                stat_modifiers_per_rank=[
                    StatModifier(source="unbreakable_will", stat_type=StatType.MAX_HEALTH, percent_multiplier=0.10)
                ]
            ),

            # --- ROGUE BRANCH ---
            SkillNode(
                id="rogue_keen_edge",
                name="Keen Edge",
                category=SkillCategory.ROGUE,
                skill_type=SkillType.PASSIVE,
                tier=1,
                max_rank=5,
                description="Increases Critical Strike Chance by 3% per rank.",
                stat_modifiers_per_rank=[
                    StatModifier(source="keen_edge", stat_type=StatType.CRITICAL_CHANCE, flat_bonus=0.03)
                ]
            ),
            SkillNode(
                id="rogue_shadow_step",
                name="Shadow Step",
                category=SkillCategory.ROGUE,
                skill_type=SkillType.ACTIVE,
                tier=2,
                max_rank=3,
                prerequisites=["rogue_keen_edge"],
                description="Teleports forward instantly, granting 0.5s of invulnerability.",
                active_ability_id="shadow_step"
            ),
            SkillNode(
                id="rogue_lethal_precision",
                name="Lethal Precision",
                category=SkillCategory.ROGUE,
                skill_type=SkillType.PASSIVE,
                tier=3,
                max_rank=3,
                prerequisites=["rogue_keen_edge"],
                description="Increases Critical Damage Multiplier by 25% per rank.",
                stat_modifiers_per_rank=[
                    StatModifier(source="lethal_precision", stat_type=StatType.CRITICAL_MULTIPLIER, flat_bonus=0.25)
                ]
            ),

            # --- MYSTIC BRANCH ---
            SkillNode(
                id="mystic_fireball",
                name="Flame Burst",
                category=SkillCategory.MYSTIC,
                skill_type=SkillType.ACTIVE,
                tier=1,
                max_rank=5,
                description="Hurls an explosive fireball that ignites targets.",
                active_ability_id="flame_burst"
            ),
            SkillNode(
                id="mystic_arcane_focus",
                name="Arcane Focus",
                category=SkillCategory.MYSTIC,
                skill_type=SkillType.PASSIVE,
                tier=1,
                max_rank=5,
                description="Increases Magic Attack by 4 and Mana Regen by 1.0 per rank.",
                stat_modifiers_per_rank=[
                    StatModifier(source="arcane_focus", stat_type=StatType.MAGIC_ATTACK, flat_bonus=4.0),
                ]
            ),
            SkillNode(
                id="mystic_frost_nova",
                name="Frost Nova",
                category=SkillCategory.MYSTIC,
                skill_type=SkillType.ACTIVE,
                tier=2,
                max_rank=3,
                prerequisites=["mystic_arcane_focus"],
                description="Freezes all enemies within a 120px radius for 2 seconds.",
                active_ability_id="frost_nova"
            ),
            SkillNode(
                id="mystic_overcharge",
                name="Chrono Surge",
                category=SkillCategory.MYSTIC,
                skill_type=SkillType.PASSIVE,
                tier=3,
                max_rank=3,
                prerequisites=["mystic_arcane_focus"],
                description="Reduces all ability cooldowns by 10% per rank.",
                stat_modifiers_per_rank=[
                    StatModifier(source="chrono_surge", stat_type=StatType.COOLDOWN_REDUCTION, flat_bonus=0.10)
                ]
            ),

            # --- SURVIVALIST BRANCH ---
            SkillNode(
                id="survival_fleet_foot",
                name="Fleet Foot",
                category=SkillCategory.SURVIVALIST,
                skill_type=SkillType.PASSIVE,
                tier=1,
                max_rank=5,
                description="Increases Movement Speed by 15 pixels/sec per rank.",
                stat_modifiers_per_rank=[
                    StatModifier(source="fleet_foot", stat_type=StatType.MOVE_SPEED, flat_bonus=15.0)
                ]
            ),
            SkillNode(
                id="survival_thick_hide",
                name="Elemental Attunement",
                category=SkillCategory.SURVIVALIST,
                skill_type=SkillType.PASSIVE,
                tier=2,
                max_rank=4,
                prerequisites=["survival_fleet_foot"],
                description="Increases all Elemental Resistances by 8% per rank.",
                stat_modifiers_per_rank=[
                    StatModifier(source="elem_attunement", stat_type=StatType.RESIST_FIRE, flat_bonus=0.08),
                    StatModifier(source="elem_attunement", stat_type=StatType.RESIST_FROST, flat_bonus=0.08),
                    StatModifier(source="elem_attunement", stat_type=StatType.RESIST_SHOCK, flat_bonus=0.08),
                    StatModifier(source="elem_attunement", stat_type=StatType.RESIST_POISON, flat_bonus=0.08),
                ]
            ),
        ]

        for node in nodes:
            self.skills[node.id] = node

    def can_upgrade(self, skill_id: str, available_points: int) -> bool:
        """Check if skill node meets point and prerequisite requirements."""
        if available_points <= 0 or skill_id not in self.skills:
            return False

        node = self.skills[skill_id]
        if node.is_maxed:
            return False

        # Verify prerequisites
        for req_id in node.prerequisites:
            if req_id not in self.skills or self.skills[req_id].current_rank == 0:
                return False

        return True

    def upgrade_skill(self, skill_id: str, available_points: int) -> int:
        """Upgrade skill rank and apply stat modifiers. Returns remaining points."""
        if not self.can_upgrade(skill_id, available_points):
            return available_points

        node = self.skills[skill_id]
        node.current_rank += 1
        points_left = available_points - 1

        # Apply stat bonuses if passive
        if node.skill_type == SkillType.PASSIVE:
            for mod in node.stat_modifiers_per_rank:
                self.stats.add_modifier(
                    StatModifier(
                        source=f"skill_{node.id}",
                        stat_type=mod.stat_type,
                        flat_bonus=mod.flat_bonus,
                        percent_multiplier=mod.percent_multiplier,
                        duration=None
                    )
                )

        return points_left

    def get_unlocked_abilities(self) -> List[str]:
        """Return list of active ability IDs unlocked via skill tree."""
        abilities = []
        for node in self.skills.values():
            if node.skill_type == SkillType.ACTIVE and node.is_unlocked and node.active_ability_id:
                abilities.append(node.active_ability_id)
        return abilities
