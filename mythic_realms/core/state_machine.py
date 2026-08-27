"""
Mythic Realms - Hierarchical Finite State Machine (FSM)
=======================================================
Robust state machine implementation for game states (Title, Gameplay,
Pause, Dialogue, Inventory, GameOver) and entity behaviors with guards,
entry/exit actions, and transition listeners.
"""

from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional, Set

from mythic_realms.core.errors import StateError
from mythic_realms.core.events import EventBus, StateChangeEvent


@dataclass
class Transition:
    from_state: str
    to_state: str
    trigger: str
    guard: Optional[Callable[[], bool]] = None
    on_transition: Optional[Callable[[], None]] = None


class State:
    """Represents an individual state in an FSM."""
    def __init__(self, name: str):
        self.name = name
        self._on_enter_callbacks: List[Callable[[], None]] = []
        self._on_exit_callbacks: List[Callable[[], None]] = []
        self._on_update_callbacks: List[Callable[[float], None]] = []

    def on_enter(self, callback: Callable[[], None]) -> "State":
        self._on_enter_callbacks.append(callback)
        return self

    def on_exit(self, callback: Callable[[], None]) -> "State":
        self._on_exit_callbacks.append(callback)
        return self

    def on_update(self, callback: Callable[[float], None]) -> "State":
        self._on_update_callbacks.append(callback)
        return self

    def enter(self) -> None:
        for cb in self._on_enter_callbacks:
            cb()

    def exit(self) -> None:
        for cb in self._on_exit_callbacks:
            cb()

    def update(self, dt: float) -> None:
        for cb in self._on_update_callbacks:
            cb(dt)

    def __repr__(self) -> str:
        return f"<State: {self.name}>"


class StateMachine:
    """Finite State Machine managing state transitions and updates."""
    def __init__(self, name: str = "RootFSM"):
        self.name = name
        self.states: Dict[str, State] = {}
        self.transitions: List[Transition] = []
        self.current_state: Optional[State] = None
        self.previous_state: Optional[State] = None
        self.history: List[str] = []
        self.max_history: int = 50

    def add_state(self, state: State | str) -> State:
        """Register a new state in the machine."""
        if isinstance(state, str):
            state = State(state)
        if state.name in self.states:
            raise StateError(f"State '{state.name}' already exists in FSM '{self.name}'")
        self.states[state.name] = state
        return state

    def add_transition(
        self,
        from_state: str,
        to_state: str,
        trigger: str,
        guard: Optional[Callable[[], bool]] = None,
        on_transition: Optional[Callable[[], None]] = None
    ) -> None:
        """Define a valid transition between two states on a trigger."""
        if from_state not in self.states:
            self.add_state(from_state)
        if to_state not in self.states:
            self.add_state(to_state)

        self.transitions.append(
            Transition(
                from_state=from_state,
                to_state=to_state,
                trigger=trigger,
                guard=guard,
                on_transition=on_transition
            )
        )

    def set_initial_state(self, state_name: str) -> None:
        """Set starting state without firing exit/transition logic."""
        if state_name not in self.states:
            self.add_state(state_name)
        self.current_state = self.states[state_name]
        self.current_state.enter()
        self.history.append(state_name)

    def trigger(self, trigger_name: str) -> bool:
        """Attempt a transition matching current state and trigger."""
        if not self.current_state:
            raise StateError(f"FSM '{self.name}' has no active state.")

        for trans in self.transitions:
            if trans.from_state == self.current_state.name and trans.trigger == trigger_name:
                # Evaluate guard condition if present
                if trans.guard is not None and not trans.guard():
                    continue

                self._execute_transition(trans)
                return True
        return False

    def change_state_force(self, target_state_name: str) -> None:
        """Forcibly transition to a state bypassing triggers and guards."""
        if target_state_name not in self.states:
            self.add_state(target_state_name)

        target_state = self.states[target_state_name]
        if self.current_state:
            self.current_state.exit()
            self.previous_state = self.current_state

        self.current_state = target_state
        self.current_state.enter()

        if len(self.history) >= self.max_history:
            self.history.pop(0)
        self.history.append(target_state_name)

        EventBus.get_instance().dispatch(
            StateChangeEvent(
                from_state=self.previous_state.name if self.previous_state else "None",
                to_state=self.current_state.name
            )
        )

    def _execute_transition(self, trans: Transition) -> None:
        target_state = self.states[trans.to_state]
        old_state_name = self.current_state.name if self.current_state else "None"

        if self.current_state:
            self.current_state.exit()
            self.previous_state = self.current_state

        if trans.on_transition:
            trans.on_transition()

        self.current_state = target_state
        self.current_state.enter()

        if len(self.history) >= self.max_history:
            self.history.pop(0)
        self.history.append(target_state.name)

        EventBus.get_instance().dispatch(
            StateChangeEvent(
                from_state=old_state_name,
                to_state=target_state.name
            )
        )

    def update(self, dt: float) -> None:
        """Forward delta time update to currently active state."""
        if self.current_state:
            self.current_state.update(dt)

    @property
    def current_state_name(self) -> str:
        return self.current_state.name if self.current_state else "None"
