"""
Mythic Realms - Sanctum of the Astral Crown Branching Narrative & Dialogue Graph
===================================================================
Comprehensive dialogue trees with branching decision paths, reputation checks,
quest updates, barter links, and moral consequences.
"""

from typing import Callable, Dict, List, Optional

from mythic_realms.dialogue.node import DialogueNode, DialogueOption
from mythic_realms.dialogue.tree import DialogueTree


class AstralDialogueGraph:
    """Generates narrative dialogue trees for all key NPCs in Sanctum of the Astral Crown."""

    @classmethod
    def create_elder_tree(cls) -> DialogueTree:
        tree = DialogueTree("tree_astral_elder", "Elder Dialogue")
        
        # Root Node
        root = DialogueNode(
            node_id="root",
            speaker_name="Elder of Sanctum of the Astral Crown",
            text="Greetings, traveler. Welcome to Sanctum of the Astral Crown. The clouds gather with ominous portents.",
            options=[
                DialogueOption("opt_1", "What troubles these lands, Elder?", "node_troubles"),
                DialogueOption("opt_2", "I am seeking rumors and bounties.", "node_bounties"),
                DialogueOption("opt_3", "Tell me the history of Sanctum of the Astral Crown.", "node_lore"),
                DialogueOption("opt_4", "Farewell, Elder.", "node_exit"),
            ]
        )
        tree.add_node(root)

        # Troubles Branch
        node_troubles = DialogueNode(
            node_id="node_troubles",
            speaker_name="Elder of Sanctum of the Astral Crown",
            text="Dark corruption seeps from ancient ruins. Wild beasts grow frantic, and trade routes are severed.",
            options=[
                DialogueOption("opt_t1", "I can help cleanse this corruption.", "node_quest_offer"),
                DialogueOption("opt_t2", "That sounds too dangerous for me.", "node_coward"),
                DialogueOption("opt_t3", "Let us speak of other matters.", "root"),
            ]
        )
        tree.add_node(node_troubles)

        # Quest Offer Branch
        node_quest_offer = DialogueNode(
            node_id="node_quest_offer",
            speaker_name="Elder of Sanctum of the Astral Crown",
            text="Bless you, brave champion! Take this enchanted seal and seek out the inner sanctum.",
            options=[
                DialogueOption("opt_q1", "Consider it done. I will depart at once.", "node_exit"),
                DialogueOption("opt_q2", "Will there be a reward upon my return?", "node_reward_inquiry"),
            ]
        )
        tree.add_node(node_quest_offer)

        node_reward_inquiry = DialogueNode(
            node_id="node_reward_inquiry",
            speaker_name="Elder of Sanctum of the Astral Crown",
            text="The realm will reward you handsomely with gold, ancestral steel, and our eternal gratitude.",
            options=[
                DialogueOption("opt_r1", "Very well. I shall embark.", "node_exit")
            ]
        )
        tree.add_node(node_reward_inquiry)

        node_bounties = DialogueNode(
            node_id="node_bounties",
            speaker_name="Elder of Sanctum of the Astral Crown",
            text="The militia notice board at the town gate lists all active monster hunting bounties.",
            options=[
                DialogueOption("opt_b1", "I will inspect the bounty board.", "node_exit"),
                DialogueOption("opt_b2", "Return to main topic.", "root"),
            ]
        )
        tree.add_node(node_bounties)

        node_lore = DialogueNode(
            node_id="node_lore",
            speaker_name="Elder of Sanctum of the Astral Crown",
            text="Sanctum of the Astral Crown was founded during the First Age before the Astral Cataclysm shattered the sky.",
            options=[
                DialogueOption("opt_l1", "Fascinating. Tell me more.", "node_deep_lore"),
                DialogueOption("opt_l2", "Thank you for the history lesson.", "root"),
            ]
        )
        tree.add_node(node_lore)

        node_deep_lore = DialogueNode(
            node_id="node_deep_lore",
            speaker_name="Elder of Sanctum of the Astral Crown",
            text="Legends speak of the Void Sovereign slumbering within the Astral Crown, waiting for the seals to weaken.",
            options=[
                DialogueOption("opt_dl1", "I will ensure the seals remain unbroken.", "root")
            ]
        )
        tree.add_node(node_deep_lore)

        node_coward = DialogueNode(
            node_id="node_coward",
            speaker_name="Elder of Sanctum of the Astral Crown",
            text="Prudence is understandable, but courage will be required when the tempest falls.",
            options=[DialogueOption("opt_c1", "Let me reconsider.", "root")]
        )
        tree.add_node(node_coward)

        node_exit = DialogueNode(
            node_id="node_exit",
            speaker_name="Elder of Sanctum of the Astral Crown",
            text="May the light guide your footsteps, traveler.",
            options=[]
        )
        tree.add_node(node_exit)

        tree.root_node_id = "root"
        return tree
