"""
Automated Tests - Engine Core, EventBus, State Machine, and Loop
================================================================
"""

import pytest

from mythic_realms.core.config import GameConfig
from mythic_realms.core.engine import EngineState, GameEngine
from mythic_realms.core.events import Event, EventBus, EventPriority, GameTickEvent
from mythic_realms.core.loop import GameLoop
from mythic_realms.core.state_machine import State, StateMachine


class TestEventBus:
    def setup_method(self):
        EventBus.reset_instance()

    def test_publish_subscribe(self):
        bus = EventBus.get_instance()
        received = []

        def listener(evt: GameTickEvent):
            received.append(evt.tick_count)

        bus.subscribe(GameTickEvent, listener)
        bus.dispatch(GameTickEvent(delta_time=0.016, tick_count=42))

        assert len(received) == 1
        assert received[0] == 42

    def test_priority_and_cancellation(self):
        bus = EventBus.get_instance()
        order = []

        def high_prio(evt: Event):
            order.append("high")
            evt.cancel()

        def low_prio(evt: Event):
            order.append("low")

        bus.subscribe(Event, low_prio, priority=EventPriority.LOW)
        bus.subscribe(Event, high_prio, priority=EventPriority.HIGH)
        bus.dispatch(Event())

        assert order == ["high"]


class TestStateMachine:
    def test_transitions_and_guards(self):
        fsm = StateMachine("TestFSM")
        can_enter_combat = False

        fsm.add_transition("IDLE", "COMBAT", "trigger_combat", guard=lambda: can_enter_combat)
        fsm.set_initial_state("IDLE")

        assert fsm.current_state_name == "IDLE"
        assert not fsm.trigger("trigger_combat")
        assert fsm.current_state_name == "IDLE"

        can_enter_combat = True
        assert fsm.trigger("trigger_combat")
        assert fsm.current_state_name == "COMBAT"


class TestGameLoop:
    def test_fixed_step_execution(self):
        ticks = 0

        def update_cb(dt: float):
            nonlocal ticks
            ticks += 1

        loop = GameLoop(update_callback=update_cb, target_tps=60)
        loop.step_fixed_ticks(10)
        assert ticks == 10
        assert loop.metrics.total_ticks == 10
