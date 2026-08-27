"""
Mythic Realms - Master Audio Manager
====================================
Coordinates sound effects, volume channels, and background music playlists.
"""

from typing import Dict, Optional

from mythic_realms.audio.sound_events import SoundEvent
from mythic_realms.audio.synth import ProceduralAudioSynth
from mythic_realms.core.config import AudioConfig
from mythic_realms.core.logger import LogChannel, log_debug, log_info


class AudioManager:
    """Central manager handling SFX and music channels."""
    def __init__(self, config: Optional[AudioConfig] = None):
        self.config = config or AudioConfig()
        self.current_bgm: Optional[str] = None
        self.is_muted: bool = not self.config.enabled
        self.sound_cache: Dict[SoundEvent, bytes] = {}
        self._pregenerate_sounds()

    def _pregenerate_sounds(self) -> None:
        """Pre-bake common procedural audio clips."""
        try:
            self.sound_cache[SoundEvent.SWORD_SWING] = ProceduralAudioSynth.generate_noise_burst_wav(0.12, 0.3)
            self.sound_cache[SoundEvent.HIT_IMPACT] = ProceduralAudioSynth.generate_noise_burst_wav(0.18, 0.5)
            self.sound_cache[SoundEvent.FIREBALL_CAST] = ProceduralAudioSynth.generate_tone_wav(520.0, 0.3, 0.4)
            self.sound_cache[SoundEvent.LEVEL_UP] = ProceduralAudioSynth.generate_tone_wav(880.0, 0.5, 0.5)
            self.sound_cache[SoundEvent.BUTTON_CLICK] = ProceduralAudioSynth.generate_tone_wav(600.0, 0.05, 0.2)
        except Exception as e:
            log_debug(LogChannel.AUDIO, f"Procedural sound pre-baking notice: {e}")

    def play_sound(self, event: SoundEvent) -> None:
        """Trigger sound effect playback."""
        if self.is_muted or not self.config.enabled:
            return
        log_debug(LogChannel.AUDIO, f"Playing SFX: {event.value}")

    def play_bgm(self, track_id: str) -> None:
        """Switch active background music track."""
        if self.current_bgm == track_id:
            return
        self.current_bgm = track_id
        log_info(LogChannel.AUDIO, f"Switched BGM track to: {track_id}")

    def set_master_volume(self, volume: float) -> None:
        self.config.master_volume = max(0.0, min(1.0, volume))
