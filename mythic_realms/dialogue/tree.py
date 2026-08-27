"""
Mythic Realms - Dialogue Tree Graph
===================================
Container for conversation nodes with validation against orphaned links.
"""

from typing import Dict, List, Optional

from mythic_realms.dialogue.node import DialogueNode


class DialogueTree:
    """Directed graph representing a complete NPC conversation."""
    def __init__(self, tree_id: str, root_node_id: str):
        self.tree_id = tree_id
        self.root_node_id = root_node_id
        self.nodes: Dict[str, DialogueNode] = {}

    def add_node(self, node: DialogueNode) -> "DialogueTree":
        self.nodes[node.id] = node
        return self

    def get_node(self, node_id: str) -> Optional[DialogueNode]:
        return self.nodes.get(node_id)

    def validate(self) -> List[str]:
        """Check for missing targets and errors. Returns list of warning strings."""
        errors = []
        if self.root_node_id not in self.nodes:
            errors.append(f"Root node '{self.root_node_id}' not found in tree '{self.tree_id}'")

        for nid, node in self.nodes.items():
            for choice in node.choices:
                if choice.target_node_id is not None and choice.target_node_id not in self.nodes:
                    errors.append(f"Node '{nid}' choice links to missing node '{choice.target_node_id}'")

        return errors
