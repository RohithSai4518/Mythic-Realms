"""
Mythic Realms - Dialogue Actions & Consequences
===============================================
Callbacks executed when dialogue nodes or choices are selected.
"""

from abc import ABC, abstractmethod
from typing import Any


class DialogueAction(ABC):
    @abstractmethod
    def execute(self, context: Any) -> None:
        pass


class StartQuestAction(DialogueAction):
    def __init__(self, quest_id: str):
        self.quest_id = quest_id

    def execute(self, context: Any) -> None:
        if hasattr(context, "quest_log"):
            context.quest_log.start_quest(self.quest_id)


class GiveGoldAction(DialogueAction):
    def __init__(self, amount: int):
        self.amount = amount

    def execute(self, context: Any) -> None:
        if hasattr(context, "wallet"):
            context.wallet.add(self.amount)


class OpenShopAction(DialogueAction):
    def __init__(self, merchant_id: str):
        self.merchant_id = merchant_id

    def execute(self, context: Any) -> None:
        if hasattr(context, "open_shop"):
            context.open_shop(self.merchant_id)
