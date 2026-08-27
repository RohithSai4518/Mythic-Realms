"""
Mythic Realms - Composable Behavior Tree Framework
===================================================
Implementation of Behavior Trees supporting Composites (Selector, Sequence),
Decorators (Inverter, Repeat, Succeeder), Conditions, and Leaf Action nodes.
"""

from abc import ABC, abstractmethod
from enum import Enum, auto
from typing import Callable, List, Optional

from mythic_realms.ai.blackboard import Blackboard


class NodeStatus(str, Enum):
    SUCCESS = "SUCCESS"
    FAILURE = "FAILURE"
    RUNNING = "RUNNING"


class BTNode(ABC):
    """Base Behavior Tree Node."""
    def __init__(self, name: str = "BTNode"):
        self.name = name

    @abstractmethod
    def tick(self, blackboard: Blackboard, dt: float) -> NodeStatus:
        """Execute node logic for this frame/tick."""
        pass


class ActionNode(BTNode):
    """Leaf node executing an arbitrary python action function."""
    def __init__(self, name: str, action_fn: Callable[[Blackboard, float], NodeStatus]):
        super().__init__(name)
        self.action_fn = action_fn

    def tick(self, blackboard: Blackboard, dt: float) -> NodeStatus:
        return self.action_fn(blackboard, dt)


class ConditionNode(BTNode):
    """Leaf node evaluating a boolean condition function."""
    def __init__(self, name: str, condition_fn: Callable[[Blackboard], bool]):
        super().__init__(name)
        self.condition_fn = condition_fn

    def tick(self, blackboard: Blackboard, dt: float) -> NodeStatus:
        return NodeStatus.SUCCESS if self.condition_fn(blackboard) else NodeStatus.FAILURE


class Sequence(BTNode):
    """Composite node executing children sequentially. Fails if any child fails."""
    def __init__(self, name: str, children: Optional[List[BTNode]] = None):
        super().__init__(name)
        self.children = children or []
        self.running_child_idx = 0

    def add_child(self, child: BTNode) -> "Sequence":
        self.children.append(child)
        return self

    def tick(self, blackboard: Blackboard, dt: float) -> NodeStatus:
        for idx in range(self.running_child_idx, len(self.children)):
            status = self.children[idx].tick(blackboard, dt)
            if status == NodeStatus.RUNNING:
                self.running_child_idx = idx
                return NodeStatus.RUNNING
            elif status == NodeStatus.FAILURE:
                self.running_child_idx = 0
                return NodeStatus.FAILURE

        self.running_child_idx = 0
        return NodeStatus.SUCCESS


class Selector(BTNode):
    """Composite node executing children until one succeeds. Succeeds if any child succeeds."""
    def __init__(self, name: str, children: Optional[List[BTNode]] = None):
        super().__init__(name)
        self.children = children or []
        self.running_child_idx = 0

    def add_child(self, child: BTNode) -> "Selector":
        self.children.append(child)
        return self

    def tick(self, blackboard: Blackboard, dt: float) -> NodeStatus:
        for idx in range(self.running_child_idx, len(self.children)):
            status = self.children[idx].tick(blackboard, dt)
            if status == NodeStatus.RUNNING:
                self.running_child_idx = idx
                return NodeStatus.RUNNING
            elif status == NodeStatus.SUCCESS:
                self.running_child_idx = 0
                return NodeStatus.SUCCESS

        self.running_child_idx = 0
        return NodeStatus.FAILURE


class Inverter(BTNode):
    """Decorator node inverting SUCCESS to FAILURE and vice-versa."""
    def __init__(self, child: BTNode, name: str = "Inverter"):
        super().__init__(name)
        self.child = child

    def tick(self, blackboard: Blackboard, dt: float) -> NodeStatus:
        status = self.child.tick(blackboard, dt)
        if status == NodeStatus.SUCCESS:
            return NodeStatus.FAILURE
        elif status == NodeStatus.FAILURE:
            return NodeStatus.SUCCESS
        return NodeStatus.RUNNING


class Succeeder(BTNode):
    """Decorator node that always returns SUCCESS on termination."""
    def __init__(self, child: BTNode, name: str = "Succeeder"):
        super().__init__(name)
        self.child = child

    def tick(self, blackboard: Blackboard, dt: float) -> NodeStatus:
        status = self.child.tick(blackboard, dt)
        if status == NodeStatus.RUNNING:
            return NodeStatus.RUNNING
        return NodeStatus.SUCCESS
