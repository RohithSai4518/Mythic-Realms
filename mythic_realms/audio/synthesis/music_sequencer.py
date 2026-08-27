"""
Mythic Realms - Retro Chiptune & Synth Music Sequencer
======================================================
Multi-channel tracker parsing musical note sequences into synthesizable audio streams.
"""

from dataclasses import dataclass, field
import math
from typing import Dict, List, Optional

from mythic_realms.audio.synthesis.wave_generator import ADSR_Envelope, WaveformGenerator


@dataclass
class NoteEvent:
    frequency: float
    duration_beats: float
    volume: float = 0.8
    waveform: str = "SQUARE"


@dataclass
class MusicTrack:
    name: str
    bpm: float = 120.0
    channel_lead: List[NoteEvent] = field(default_factory=list)
    channel_bass: List[NoteEvent] = field(default_factory=list)
    channel_pad: List[NoteEvent] = field(default_factory=list)


class MusicSequencer:
    """Renders programmatic music tracks into raw PCM sample buffers."""

    NOTE_FREQS = {
        "C3": 130.81, "D3": 146.83, "E3": 164.81, "F3": 174.61, "G3": 196.00, "A3": 220.00, "B3": 246.94,
        "C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.00, "A4": 440.00, "B4": 493.88,
        "C5": 523.25, "D5": 587.33, "E5": 659.25, "F5": 698.46, "G5": 783.99, "A5": 880.00, "B5": 987.77,
    }

    @classmethod
    def build_oakhaven_theme(cls) -> MusicTrack:
        track = MusicTrack(name="Oakhaven Serenade", bpm=110.0)
        # Gentle melody
        melody_notes = [("E4", 1.0), ("G4", 1.0), ("A4", 2.0), ("G4", 1.0), ("E4", 1.0), ("D4", 2.0)]
        for n, beats in melody_notes:
            freq = cls.NOTE_FREQS.get(n, 440.0)
            track.channel_lead.append(NoteEvent(freq, beats, volume=0.7, waveform="TRIANGLE"))

        # Bassline
        bass_notes = [("C3", 2.0), ("E3", 2.0), ("G3", 2.0), ("C3", 2.0)]
        for n, beats in bass_notes:
            freq = cls.NOTE_FREQS.get(n, 130.81)
            track.channel_bass.append(NoteEvent(freq, beats, volume=0.9, waveform="TRIANGLE"))

        return track
