"""
Mythic Realms - Dialogue Node & Choice Structure
=================================================
Data models for dialogue conversations with speaker metadata and response options.
"""

from dataclasses import dataclass, field
from typing import List, Optional

from mythic_realms.dialogue.actions import DialogueAction
from mythic_realms.dialogue.conditions import DialogueCondition


@dataclass
class DialogueChoice:
    text: str
    target_node_id: Optional[str]  # None = ends conversation
    condition: Optional[DialogueCondition] = None
    actions: List[DialogueAction] = field(default_factory=list)


@dataclass
class DialogueNode:
    id: str
    speaker_name: str
    text: str
    choices: List[DialogueChoice] = field(default_factory=list)
    on_enter_actions: List[DialogueAction] = field(default_factory=list)
