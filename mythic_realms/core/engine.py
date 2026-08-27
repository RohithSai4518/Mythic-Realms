"""
Mythic Realms - Core Game Engine Orchestrator
=============================================
Central engine lifecycle coordinator initializing subsystems, driving
the game loop, managing scene transitions, and cleanly shutting down.
"""

from enum import Enum, auto
import time
from typing import Any, Callable, Dict, Optional

from mythic_realms.core.config import GameConfig
from mythic_realms.core.errors import EngineError
from mythic_realms.core.events import EventBus, GameTickEvent
from mythic_realms.core.logger import GameLogger, LogChannel, log_info, log_error, log_warning
from mythic_realms.core.loop import GameLoop
from mythic_realms.core.state_machine import StateMachine


class EngineState(str, Enum):
    UNINITIALIZED = "UNINITIALIZED"
    INITIALIZING = "INITIALIZING"
    TITLE_SCREEN = "TITLE_SCREEN"
    PLAYING = "PLAYING"
    PAUSED = "PAUSED"
    DIALOGUE = "DIALOGUE"
    INVENTORY = "INVENTORY"
    SKILL_TREE = "SKILL_TREE"
    GAME_OVER = "GAME_OVER"
    VICTORY = "VICTORY"
    SHUTTING_DOWN = "SHUTTING_DOWN"
    TERMINATED = "TERMINATED"


class GameEngine:
    """Master game engine managing configuration, loop, scenes, and subsystems."""
    def __init__(self, config: Optional[GameConfig] = None):
        self.config = config or GameConfig.load()
        self.logger = GameLogger.initialize(
            log_level=self.config.debug.log_level,
            console_output=True
        )
        self.event_bus = EventBus.get_instance()
        self.state_machine = StateMachine("EngineFSM")
        self._setup_fsm()

        self.loop = GameLoop(
            update_callback=self._on_update,
            render_callback=self._on_render,
            target_tps=self.config.display.simulation_tps,
            target_fps=self.config.display.target_fps
        )

        self.subsystems: Dict[str, Any] = {}
        self.is_initialized = False
        self.tick_counter = 0

    def _setup_fsm(self) -> None:
        """Register all primary game engine states."""
        for state in EngineState:
            self.state_machine.add_state(state.value)
        self.state_machine.set_initial_state(EngineState.UNINITIALIZED.value)

    def register_subsystem(self, name: str, subsystem: Any) -> None:
        """Attach a subsystem to the engine (e.g. World, Combat, QuestManager)."""
        self.subsystems[name] = subsystem
        log_info(LogChannel.ENGINE, f"Subsystem registered: {name}")

    def get_subsystem(self, name: str) -> Optional[Any]:
        return self.subsystems.get(name)

    def initialize(self) -> None:
        """Initialize all subsystems, seed data, and enter initial game state."""
        log_info(LogChannel.ENGINE, f"Initializing {self.config.display.title} v{self.config.display.version}...")
        self.state_machine.change_state_force(EngineState.INITIALIZING.value)

        try:
            # Initialize subsystems that declare an initialize() method
            for name, sub in self.subsystems.items():
                if hasattr(sub, "initialize") and callable(sub.initialize):
                    sub.initialize()

            self.is_initialized = True
            self.state_machine.change_state_force(EngineState.TITLE_SCREEN.value)
            log_info(LogChannel.ENGINE, "Engine initialization completed successfully.")
        except Exception as e:
            log_error(LogChannel.ENGINE, f"Engine initialization failed: {e}")
            raise EngineError(f"Engine failed to initialize: {e}")

    def start_game(self) -> None:
        """Transition into active PLAYING state."""
        if not self.is_initialized:
            self.initialize()
        self.state_machine.change_state_force(EngineState.PLAYING.value)
        log_info(LogChannel.ENGINE, "New game started. State: PLAYING")

    def pause_game(self) -> None:
        if self.state_machine.current_state_name == EngineState.PLAYING.value:
            self.state_machine.change_state_force(EngineState.PAUSED.value)
            log_info(LogChannel.ENGINE, "Game paused.")

    def resume_game(self) -> None:
        if self.state_machine.current_state_name == EngineState.PAUSED.value:
            self.state_machine.change_state_force(EngineState.PLAYING.value)
            log_info(LogChannel.ENGINE, "Game resumed.")

    def run(self) -> None:
        """Start the continuous game loop until stopped."""
        if not self.is_initialized:
            self.initialize()
        self.loop.start()
        while self.loop.is_running:
            self.loop.tick_frame()

    def stop(self) -> None:
        """Gracefully stop loop and shut down engine."""
        log_info(LogChannel.ENGINE, "Shutting down game engine...")
        self.state_machine.change_state_force(EngineState.SHUTTING_DOWN.value)
        self.loop.stop()

        for name, sub in reversed(list(self.subsystems.items())):
            if hasattr(sub, "shutdown") and callable(sub.shutdown):
                try:
                    sub.shutdown()
                except Exception as e:
                    log_warning(LogChannel.ENGINE, f"Error during {name} shutdown: {e}")

        self.state_machine.change_state_force(EngineState.TERMINATED.value)
        log_info(LogChannel.ENGINE, "Engine terminated.")

    def _on_update(self, dt: float) -> None:
        """Fixed simulation tick dispatched to active state and subsystems."""
        self.tick_counter += 1
        current_state = self.state_machine.current_state_name

        # Dispatch engine tick event
        self.event_bus.dispatch(GameTickEvent(delta_time=dt, tick_count=self.tick_counter))

        # Update state machine
        self.state_machine.update(dt)

        # Update subsystems if in an active simulation state
        if current_state in (EngineState.PLAYING.value, EngineState.DIALOGUE.value, EngineState.INVENTORY.value):
            for name, sub in self.subsystems.items():
                if hasattr(sub, "update") and callable(sub.update):
                    sub.update(dt)

    def _on_render(self, alpha: float) -> None:
        """Rendering callback called once per display frame."""
        for name, sub in self.subsystems.items():
            if hasattr(sub, "render") and callable(sub.render):
                sub.render(alpha)
