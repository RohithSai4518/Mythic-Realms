"""
Mythic Realms - Dialogue Session Manager
========================================
Runs active dialogue sessions, evaluates visible player choices,
and dispatches dialogue events.
"""

from typing import Any, Dict, List, Optional

from mythic_realms.core.events import DialogueChoiceEvent, EventBus
from mythic_realms.dialogue.node import DialogueChoice, DialogueNode
from mythic_realms.dialogue.tree import DialogueTree


class DialogueManager:
    """Manages active dialogue conversation state and tree registry."""
    def __init__(self):
        self.trees: Dict[str, DialogueTree] = {}
        self.active_tree: Optional[DialogueTree] = None
        self.current_node: Optional[DialogueNode] = None
        self.context: Optional[Any] = None
        self.is_in_dialogue: bool = False
        self.event_bus = EventBus.get_instance()
        self._init_default_dialogues()

    def register_tree(self, tree: DialogueTree) -> None:
        self.trees[tree.tree_id] = tree

    def start_dialogue(self, tree_id: str, context: Optional[Any] = None) -> bool:
        if tree_id not in self.trees:
            return False

        self.active_tree = self.trees[tree_id]
        self.context = context
        self.is_in_dialogue = True
        self.current_node = self.active_tree.get_node(self.active_tree.root_node_id)

        if self.current_node:
            for action in self.current_node.on_enter_actions:
                action.execute(self.context)

        return True

    def get_valid_choices(self) -> List[DialogueChoice]:
        if not self.current_node:
            return []

        valid = []
        for choice in self.current_node.choices:
            if choice.condition is None or choice.condition.evaluate(self.context):
                valid.append(choice)
        return valid

    def select_choice(self, choice_index: int) -> bool:
        """Select a visible choice by index. Returns True if dialogue continues, False if ended."""
        choices = self.get_valid_choices()
        if not (0 <= choice_index < len(choices)):
            return False

        choice = choices[choice_index]

        # Execute choice actions
        for act in choice.actions:
            act.execute(self.context)

        self.event_bus.dispatch(
            DialogueChoiceEvent(
                dialogue_id=self.active_tree.tree_id if self.active_tree else "",
                node_id=self.current_node.id if self.current_node else "",
                choice_index=choice_index
            )
        )

        # Transition to next node or end
        if choice.target_node_id is None:
            self.end_dialogue()
            return False

        next_node = self.active_tree.get_node(choice.target_node_id) if self.active_tree else None
        if not next_node:
            self.end_dialogue()
            return False

        self.current_node = next_node
        for act in self.current_node.on_enter_actions:
            act.execute(self.context)

        return True

    def end_dialogue(self) -> None:
        self.is_in_dialogue = False
        self.active_tree = None
        self.current_node = None
        self.context = None

    def _init_default_dialogues(self) -> None:
        # Cedric Dialogue
        t_cedric = DialogueTree("dialogue_cedric_intro", "root")
        n_root = DialogueNode(
            id="root",
            speaker_name="Elder Cedric",
            text="Greetings, traveller. The Whispering Woods grow darker by the day. Corrupted beasts threaten our valley.",
            choices=[
                DialogueChoice(text="I am ready to help. What must be done?", target_node_id="quest_offer"),
                DialogueChoice(text="Who are you?", target_node_id="lore"),
                DialogueChoice(text="Farewell, Elder.", target_node_id=None),
            ]
        )
        n_quest = DialogueNode(
            id="quest_offer",
            speaker_name="Elder Cedric",
            text="Head to the Whispering Woods. Eliminate 5 Goblin Skirmishers and report back to me.",
            choices=[
                DialogueChoice(text="Consider it done.", target_node_id=None),
                DialogueChoice(text="I need better equipment first.", target_node_id="advice_blacksmith")
            ]
        )
        n_lore = DialogueNode(
            id="lore",
            speaker_name="Elder Cedric",
            text="I am Cedric, elder of Oakhaven. We have guarded these sacred vales for three generations.",
            choices=[
                DialogueChoice(text="Back to business.", target_node_id="root"),
                DialogueChoice(text="Goodbye.", target_node_id=None)
            ]
        )
        n_advice = DialogueNode(
            id="advice_blacksmith",
            speaker_name="Elder Cedric",
            text="Speak with Blacksmith Torren by the forge. He will outfit you with a sturdy blade.",
            choices=[
                DialogueChoice(text="Thank you, Elder.", target_node_id=None)
            ]
        )
        t_cedric.add_node(n_root).add_node(n_quest).add_node(n_lore).add_node(n_advice)
        self.register_tree(t_cedric)
