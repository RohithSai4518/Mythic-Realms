"""
Mythic Realms - Waveform Generators & DSP Audio Math
====================================================
Generates pure tone arrays (Sine, Square, Triangle, Sawtooth, White Noise)
for procedural chiptune sound effects without external audio files.
"""

import math
import random
from typing import List


class WaveformType:
    SINE = "SINE"
    SQUARE = "SQUARE"
    TRIANGLE = "TRIANGLE"
    SAWTOOTH = "SAWTOOTH"
    NOISE = "NOISE"


class WaveformGenerator:
    SAMPLE_RATE = 44100

    @classmethod
    def generate_sine(cls, frequency: float, duration_seconds: float) -> List[float]:
        total_samples = int(cls.SAMPLE_RATE * duration_seconds)
        samples = []
        for i in range(total_samples):
            t = i / cls.SAMPLE_RATE
            val = math.sin(2.0 * math.pi * frequency * t)
            samples.append(val)
        return samples

    @classmethod
    def generate_square(cls, frequency: float, duration_seconds: float, duty_cycle: float = 0.5) -> List[float]:
        total_samples = int(cls.SAMPLE_RATE * duration_seconds)
        samples = []
        period = cls.SAMPLE_RATE / frequency
        for i in range(total_samples):
            pos = (i % period) / period
            val = 1.0 if pos < duty_cycle else -1.0
            samples.append(val)
        return samples

    @classmethod
    def generate_triangle(cls, frequency: float, duration_seconds: float) -> List[float]:
        total_samples = int(cls.SAMPLE_RATE * duration_seconds)
        samples = []
        period = cls.SAMPLE_RATE / frequency
        for i in range(total_samples):
            pos = (i % period) / period
            val = 4.0 * abs(pos - 0.5) - 1.0
            samples.append(val)
        return samples

    @classmethod
    def generate_noise(cls, duration_seconds: float) -> List[float]:
        total_samples = int(cls.SAMPLE_RATE * duration_seconds)
        return [random.uniform(-1.0, 1.0) for _ in range(total_samples)]


class ADSR_Envelope:
    """Attack, Decay, Sustain, Release volume envelope."""

    def __init__(self, attack_sec: float = 0.05, decay_sec: float = 0.1, sustain_lvl: float = 0.7, release_sec: float = 0.2):
        self.attack_sec = attack_sec
        self.decay_sec = decay_sec
        self.sustain_lvl = sustain_lvl
        self.release_sec = release_sec

    def apply(self, samples: List[float]) -> List[float]:
        total = len(samples)
        rate = WaveformGenerator.SAMPLE_RATE
        att_samples = int(self.attack_sec * rate)
        dec_samples = int(self.decay_sec * rate)
        rel_samples = int(self.release_sec * rate)
        sustain_samples = max(0, total - (att_samples + dec_samples + rel_samples))

        output = []
        for idx, s in enumerate(samples):
            vol = 1.0
            if idx < att_samples:
                vol = idx / max(1, att_samples)
            elif idx < att_samples + dec_samples:
                p = (idx - att_samples) / max(1, dec_samples)
                vol = 1.0 - (p * (1.0 - self.sustain_lvl))
            elif idx < att_samples + dec_samples + sustain_samples:
                vol = self.sustain_lvl
            else:
                p = (idx - (att_samples + dec_samples + sustain_samples)) / max(1, rel_samples)
                vol = max(0.0, self.sustain_lvl * (1.0 - p))
            output.append(s * vol)

        return output
