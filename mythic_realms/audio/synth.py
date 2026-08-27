"""
Mythic Realms - Pure-Python Procedural Sound Synthesizer
========================================================
Generates waveform audio data (Sine, Square, Noise bursts) using standard library
math and wave/struct modules, providing 100% clean, license-free procedural SFX.
"""

import io
import math
import struct
import wave
from typing import Optional


class ProceduralAudioSynth:
    """Generates procedural sound effect buffers without external assets."""

    @staticmethod
    def generate_tone_wav(
        frequency: float = 440.0,
        duration_sec: float = 0.25,
        volume: float = 0.5,
        sample_rate: int = 22050,
        decay: float = 0.8
    ) -> bytes:
        """Generate a decaying sine wave as standard PCM WAV byte buffer."""
        num_samples = int(sample_rate * duration_sec)
        buf = io.BytesIO()

        with wave.open(buf, "wb") as wav_file:
            wav_file.setnchannels(1)  # Mono
            wav_file.setsampwidth(2)  # 16-bit
            wav_file.setframerate(sample_rate)

            frames = bytearray()
            for i in range(num_samples):
                t = float(i) / sample_rate
                env = math.exp(-decay * t * (1.0 / duration_sec))
                sample_val = math.sin(2.0 * math.pi * frequency * t) * env * volume
                clamped = max(-1.0, min(1.0, sample_val))
                int_sample = int(clamped * 32767.0)
                frames.extend(struct.pack("<h", int_sample))

            wav_file.writeframes(frames)

        return buf.getvalue()

    @staticmethod
    def generate_noise_burst_wav(
        duration_sec: float = 0.15,
        volume: float = 0.4,
        sample_rate: int = 22050
    ) -> bytes:
        """Generate white noise burst (for hit impacts and sword swings)."""
        import random
        num_samples = int(sample_rate * duration_sec)
        buf = io.BytesIO()

        with wave.open(buf, "wb") as wav_file:
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(sample_rate)

            frames = bytearray()
            for i in range(num_samples):
                t = float(i) / sample_rate
                env = 1.0 - (t / duration_sec)
                sample_val = random.uniform(-1.0, 1.0) * env * volume
                int_sample = int(sample_val * 32767.0)
                frames.extend(struct.pack("<h", int_sample))

            wav_file.writeframes(frames)

        return buf.getvalue()
