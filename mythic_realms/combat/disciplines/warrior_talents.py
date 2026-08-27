"""
Mythic Realms - Warrior Juggernaut Talent Tree & Mastery Disciplines
"""

from dataclasses import dataclass, field
from typing import Dict, List, Optional
from mythic_realms.entities.stats import StatModifier, StatType


@dataclass
class MasteryNode:
    node_id: str
    name: str
    tier: int
    max_points: int
    current_points: int = 0
    modifiers_per_point: List[StatModifier] = field(default_factory=list)
    description: str = ""


class WarriorMasteryTree:
    """Full 5-tier talent specialization for Warrior Juggernaut."""
    def __init__(self):
        self.nodes: Dict[str, MasteryNode] = {}

    def build_tree(self) -> None:
        self.nodes["warrior_t1_n1"] = MasteryNode(
            node_id="warrior_t1_n1",
            name="Warrior Juggernaut Tier 1 Perk 1",
            tier=1,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_1_1", StatType.PHYSICAL_ATTACK, flat_bonus=2.5),
                StatModifier("warrior_mod_1_1_hp", StatType.MAX_HEALTH, flat_bonus=15.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t1_n2"] = MasteryNode(
            node_id="warrior_t1_n2",
            name="Warrior Juggernaut Tier 1 Perk 2",
            tier=1,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_1_2", StatType.PHYSICAL_ATTACK, flat_bonus=2.5),
                StatModifier("warrior_mod_1_2_hp", StatType.MAX_HEALTH, flat_bonus=15.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t1_n3"] = MasteryNode(
            node_id="warrior_t1_n3",
            name="Warrior Juggernaut Tier 1 Perk 3",
            tier=1,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_1_3", StatType.PHYSICAL_ATTACK, flat_bonus=2.5),
                StatModifier("warrior_mod_1_3_hp", StatType.MAX_HEALTH, flat_bonus=15.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t1_n4"] = MasteryNode(
            node_id="warrior_t1_n4",
            name="Warrior Juggernaut Tier 1 Perk 4",
            tier=1,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_1_4", StatType.PHYSICAL_ATTACK, flat_bonus=2.5),
                StatModifier("warrior_mod_1_4_hp", StatType.MAX_HEALTH, flat_bonus=15.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t1_n5"] = MasteryNode(
            node_id="warrior_t1_n5",
            name="Warrior Juggernaut Tier 1 Perk 5",
            tier=1,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_1_5", StatType.PHYSICAL_ATTACK, flat_bonus=2.5),
                StatModifier("warrior_mod_1_5_hp", StatType.MAX_HEALTH, flat_bonus=15.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t1_n6"] = MasteryNode(
            node_id="warrior_t1_n6",
            name="Warrior Juggernaut Tier 1 Perk 6",
            tier=1,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_1_6", StatType.PHYSICAL_ATTACK, flat_bonus=2.5),
                StatModifier("warrior_mod_1_6_hp", StatType.MAX_HEALTH, flat_bonus=15.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t1_n7"] = MasteryNode(
            node_id="warrior_t1_n7",
            name="Warrior Juggernaut Tier 1 Perk 7",
            tier=1,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_1_7", StatType.PHYSICAL_ATTACK, flat_bonus=2.5),
                StatModifier("warrior_mod_1_7_hp", StatType.MAX_HEALTH, flat_bonus=15.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t1_n8"] = MasteryNode(
            node_id="warrior_t1_n8",
            name="Warrior Juggernaut Tier 1 Perk 8",
            tier=1,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_1_8", StatType.PHYSICAL_ATTACK, flat_bonus=2.5),
                StatModifier("warrior_mod_1_8_hp", StatType.MAX_HEALTH, flat_bonus=15.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t2_n1"] = MasteryNode(
            node_id="warrior_t2_n1",
            name="Warrior Juggernaut Tier 2 Perk 1",
            tier=2,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_2_1", StatType.PHYSICAL_ATTACK, flat_bonus=5.0),
                StatModifier("warrior_mod_2_1_hp", StatType.MAX_HEALTH, flat_bonus=30.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t2_n2"] = MasteryNode(
            node_id="warrior_t2_n2",
            name="Warrior Juggernaut Tier 2 Perk 2",
            tier=2,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_2_2", StatType.PHYSICAL_ATTACK, flat_bonus=5.0),
                StatModifier("warrior_mod_2_2_hp", StatType.MAX_HEALTH, flat_bonus=30.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t2_n3"] = MasteryNode(
            node_id="warrior_t2_n3",
            name="Warrior Juggernaut Tier 2 Perk 3",
            tier=2,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_2_3", StatType.PHYSICAL_ATTACK, flat_bonus=5.0),
                StatModifier("warrior_mod_2_3_hp", StatType.MAX_HEALTH, flat_bonus=30.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t2_n4"] = MasteryNode(
            node_id="warrior_t2_n4",
            name="Warrior Juggernaut Tier 2 Perk 4",
            tier=2,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_2_4", StatType.PHYSICAL_ATTACK, flat_bonus=5.0),
                StatModifier("warrior_mod_2_4_hp", StatType.MAX_HEALTH, flat_bonus=30.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t2_n5"] = MasteryNode(
            node_id="warrior_t2_n5",
            name="Warrior Juggernaut Tier 2 Perk 5",
            tier=2,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_2_5", StatType.PHYSICAL_ATTACK, flat_bonus=5.0),
                StatModifier("warrior_mod_2_5_hp", StatType.MAX_HEALTH, flat_bonus=30.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t2_n6"] = MasteryNode(
            node_id="warrior_t2_n6",
            name="Warrior Juggernaut Tier 2 Perk 6",
            tier=2,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_2_6", StatType.PHYSICAL_ATTACK, flat_bonus=5.0),
                StatModifier("warrior_mod_2_6_hp", StatType.MAX_HEALTH, flat_bonus=30.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t2_n7"] = MasteryNode(
            node_id="warrior_t2_n7",
            name="Warrior Juggernaut Tier 2 Perk 7",
            tier=2,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_2_7", StatType.PHYSICAL_ATTACK, flat_bonus=5.0),
                StatModifier("warrior_mod_2_7_hp", StatType.MAX_HEALTH, flat_bonus=30.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t2_n8"] = MasteryNode(
            node_id="warrior_t2_n8",
            name="Warrior Juggernaut Tier 2 Perk 8",
            tier=2,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_2_8", StatType.PHYSICAL_ATTACK, flat_bonus=5.0),
                StatModifier("warrior_mod_2_8_hp", StatType.MAX_HEALTH, flat_bonus=30.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t3_n1"] = MasteryNode(
            node_id="warrior_t3_n1",
            name="Warrior Juggernaut Tier 3 Perk 1",
            tier=3,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_3_1", StatType.PHYSICAL_ATTACK, flat_bonus=7.5),
                StatModifier("warrior_mod_3_1_hp", StatType.MAX_HEALTH, flat_bonus=45.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t3_n2"] = MasteryNode(
            node_id="warrior_t3_n2",
            name="Warrior Juggernaut Tier 3 Perk 2",
            tier=3,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_3_2", StatType.PHYSICAL_ATTACK, flat_bonus=7.5),
                StatModifier("warrior_mod_3_2_hp", StatType.MAX_HEALTH, flat_bonus=45.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t3_n3"] = MasteryNode(
            node_id="warrior_t3_n3",
            name="Warrior Juggernaut Tier 3 Perk 3",
            tier=3,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_3_3", StatType.PHYSICAL_ATTACK, flat_bonus=7.5),
                StatModifier("warrior_mod_3_3_hp", StatType.MAX_HEALTH, flat_bonus=45.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t3_n4"] = MasteryNode(
            node_id="warrior_t3_n4",
            name="Warrior Juggernaut Tier 3 Perk 4",
            tier=3,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_3_4", StatType.PHYSICAL_ATTACK, flat_bonus=7.5),
                StatModifier("warrior_mod_3_4_hp", StatType.MAX_HEALTH, flat_bonus=45.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t3_n5"] = MasteryNode(
            node_id="warrior_t3_n5",
            name="Warrior Juggernaut Tier 3 Perk 5",
            tier=3,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_3_5", StatType.PHYSICAL_ATTACK, flat_bonus=7.5),
                StatModifier("warrior_mod_3_5_hp", StatType.MAX_HEALTH, flat_bonus=45.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t3_n6"] = MasteryNode(
            node_id="warrior_t3_n6",
            name="Warrior Juggernaut Tier 3 Perk 6",
            tier=3,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_3_6", StatType.PHYSICAL_ATTACK, flat_bonus=7.5),
                StatModifier("warrior_mod_3_6_hp", StatType.MAX_HEALTH, flat_bonus=45.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t3_n7"] = MasteryNode(
            node_id="warrior_t3_n7",
            name="Warrior Juggernaut Tier 3 Perk 7",
            tier=3,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_3_7", StatType.PHYSICAL_ATTACK, flat_bonus=7.5),
                StatModifier("warrior_mod_3_7_hp", StatType.MAX_HEALTH, flat_bonus=45.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t3_n8"] = MasteryNode(
            node_id="warrior_t3_n8",
            name="Warrior Juggernaut Tier 3 Perk 8",
            tier=3,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_3_8", StatType.PHYSICAL_ATTACK, flat_bonus=7.5),
                StatModifier("warrior_mod_3_8_hp", StatType.MAX_HEALTH, flat_bonus=45.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t4_n1"] = MasteryNode(
            node_id="warrior_t4_n1",
            name="Warrior Juggernaut Tier 4 Perk 1",
            tier=4,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_4_1", StatType.PHYSICAL_ATTACK, flat_bonus=10.0),
                StatModifier("warrior_mod_4_1_hp", StatType.MAX_HEALTH, flat_bonus=60.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t4_n2"] = MasteryNode(
            node_id="warrior_t4_n2",
            name="Warrior Juggernaut Tier 4 Perk 2",
            tier=4,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_4_2", StatType.PHYSICAL_ATTACK, flat_bonus=10.0),
                StatModifier("warrior_mod_4_2_hp", StatType.MAX_HEALTH, flat_bonus=60.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t4_n3"] = MasteryNode(
            node_id="warrior_t4_n3",
            name="Warrior Juggernaut Tier 4 Perk 3",
            tier=4,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_4_3", StatType.PHYSICAL_ATTACK, flat_bonus=10.0),
                StatModifier("warrior_mod_4_3_hp", StatType.MAX_HEALTH, flat_bonus=60.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t4_n4"] = MasteryNode(
            node_id="warrior_t4_n4",
            name="Warrior Juggernaut Tier 4 Perk 4",
            tier=4,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_4_4", StatType.PHYSICAL_ATTACK, flat_bonus=10.0),
                StatModifier("warrior_mod_4_4_hp", StatType.MAX_HEALTH, flat_bonus=60.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t4_n5"] = MasteryNode(
            node_id="warrior_t4_n5",
            name="Warrior Juggernaut Tier 4 Perk 5",
            tier=4,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_4_5", StatType.PHYSICAL_ATTACK, flat_bonus=10.0),
                StatModifier("warrior_mod_4_5_hp", StatType.MAX_HEALTH, flat_bonus=60.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t4_n6"] = MasteryNode(
            node_id="warrior_t4_n6",
            name="Warrior Juggernaut Tier 4 Perk 6",
            tier=4,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_4_6", StatType.PHYSICAL_ATTACK, flat_bonus=10.0),
                StatModifier("warrior_mod_4_6_hp", StatType.MAX_HEALTH, flat_bonus=60.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t4_n7"] = MasteryNode(
            node_id="warrior_t4_n7",
            name="Warrior Juggernaut Tier 4 Perk 7",
            tier=4,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_4_7", StatType.PHYSICAL_ATTACK, flat_bonus=10.0),
                StatModifier("warrior_mod_4_7_hp", StatType.MAX_HEALTH, flat_bonus=60.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t4_n8"] = MasteryNode(
            node_id="warrior_t4_n8",
            name="Warrior Juggernaut Tier 4 Perk 8",
            tier=4,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_4_8", StatType.PHYSICAL_ATTACK, flat_bonus=10.0),
                StatModifier("warrior_mod_4_8_hp", StatType.MAX_HEALTH, flat_bonus=60.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t5_n1"] = MasteryNode(
            node_id="warrior_t5_n1",
            name="Warrior Juggernaut Tier 5 Perk 1",
            tier=5,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_5_1", StatType.PHYSICAL_ATTACK, flat_bonus=12.5),
                StatModifier("warrior_mod_5_1_hp", StatType.MAX_HEALTH, flat_bonus=75.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t5_n2"] = MasteryNode(
            node_id="warrior_t5_n2",
            name="Warrior Juggernaut Tier 5 Perk 2",
            tier=5,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_5_2", StatType.PHYSICAL_ATTACK, flat_bonus=12.5),
                StatModifier("warrior_mod_5_2_hp", StatType.MAX_HEALTH, flat_bonus=75.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t5_n3"] = MasteryNode(
            node_id="warrior_t5_n3",
            name="Warrior Juggernaut Tier 5 Perk 3",
            tier=5,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_5_3", StatType.PHYSICAL_ATTACK, flat_bonus=12.5),
                StatModifier("warrior_mod_5_3_hp", StatType.MAX_HEALTH, flat_bonus=75.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t5_n4"] = MasteryNode(
            node_id="warrior_t5_n4",
            name="Warrior Juggernaut Tier 5 Perk 4",
            tier=5,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_5_4", StatType.PHYSICAL_ATTACK, flat_bonus=12.5),
                StatModifier("warrior_mod_5_4_hp", StatType.MAX_HEALTH, flat_bonus=75.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t5_n5"] = MasteryNode(
            node_id="warrior_t5_n5",
            name="Warrior Juggernaut Tier 5 Perk 5",
            tier=5,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_5_5", StatType.PHYSICAL_ATTACK, flat_bonus=12.5),
                StatModifier("warrior_mod_5_5_hp", StatType.MAX_HEALTH, flat_bonus=75.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t5_n6"] = MasteryNode(
            node_id="warrior_t5_n6",
            name="Warrior Juggernaut Tier 5 Perk 6",
            tier=5,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_5_6", StatType.PHYSICAL_ATTACK, flat_bonus=12.5),
                StatModifier("warrior_mod_5_6_hp", StatType.MAX_HEALTH, flat_bonus=75.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t5_n7"] = MasteryNode(
            node_id="warrior_t5_n7",
            name="Warrior Juggernaut Tier 5 Perk 7",
            tier=5,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_5_7", StatType.PHYSICAL_ATTACK, flat_bonus=12.5),
                StatModifier("warrior_mod_5_7_hp", StatType.MAX_HEALTH, flat_bonus=75.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        self.nodes["warrior_t5_n8"] = MasteryNode(
            node_id="warrior_t5_n8",
            name="Warrior Juggernaut Tier 5 Perk 8",
            tier=5,
            max_points=5,
            modifiers_per_point=[
                StatModifier("warrior_mod_5_8", StatType.PHYSICAL_ATTACK, flat_bonus=12.5),
                StatModifier("warrior_mod_5_8_hp", StatType.MAX_HEALTH, flat_bonus=75.0),
            ],
            description="Empowers Warrior Juggernaut with heightened offensive and defensive potency.",
        )
        return
