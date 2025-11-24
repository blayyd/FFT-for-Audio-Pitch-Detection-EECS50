import numpy as np
import math

NOTE_NAMES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B']

def freq_to_note(freq):
    """Convert frequency in Hz to nearest musical note (e.g., 'A4')"""
    if freq <= 0:
        return "Silence"
    midi_note = 69 + 12 * math.log2(freq / 440.0)
    midi_note = round(midi_note)
    if midi_note < 0 or midi_note > 127:
        return "Out of Range"
    note = NOTE_NAMES[midi_note % 12]
    octave = midi_note // 12 - 1
    return f"{note}{octave}"

def detect_pitch(audio_chunk, sample_rate):
    """Detect dominant pitch from audio chunk using FFT"""
    if len(audio_chunk) < 2:
        return 0.0
    if audio_chunk.dtype != np.float32:
        max_abs = np.max(np.abs(audio_chunk))
        if max_abs == 0:
            return 0.0
        audio_chunk = audio_chunk.astype(np.float32) / max_abs
    windowed = audio_chunk * np.hanning(len(audio_chunk))
    fft_result = np.fft.rfft(windowed)
    fft_magnitude = np.abs(fft_result)
    peak_index = np.argmax(fft_magnitude[1:]) + 1
    freq = peak_index * sample_rate / len(audio_chunk)
    if freq < 60 or freq > 1500:
        return 0.0
    return freq