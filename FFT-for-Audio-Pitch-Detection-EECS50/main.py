import numpy as np
from scipy.io import wavfile
import math
import argparse
import os
import sys
import time
import sounddevice as sd

# Constants
SAMPLE_RATE = 44100      # Hz (Standard sample rate for the analysis logic)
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

# ----------------------------------------------------------------------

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

# ----------------------------------------------------------------------

def live_pitch_detection():
    """Capture audio from the microphone and detect pitch in real-time."""
    print("Live Pitch Detection (Press Ctrl+C to stop)")
    
    def callback(indata, frames, time, status):
        if status:
            print(status)
        freq = detect_pitch(indata[:, 0], SAMPLE_RATE)
        if freq > 0:
            note = freq_to_note(freq)
            print(f"Detected Note: {note}, Frequency: {freq:.2f} Hz")

    with sd.InputStream(callback=callback, channels=1, samplerate=SAMPLE_RATE):
        while True:
            time.sleep(1)

# ----------------------------------------------------------------------

def main_file_based(filepath=None):
    """Main function for local/VSCode usage. Provide --file or input a path."""
    print("Local Guitar Tuner (File-Based)")
    if not filepath:
        filepath = input("Path to .wav file: ").strip()
    if not filepath:
        print("No file provided. Exiting.")
        return

    if not os.path.isfile(filepath):
        print(f"File not found: {filepath}")
        return

    try:
        samplerate, data = wavfile.read(filepath)

        if samplerate != SAMPLE_RATE:
            print(f" Warning: File sample rate ({samplerate} Hz) differs from analysis rate ({SAMPLE_RATE} Hz).")
            analysis_rate = samplerate
        else:
            analysis_rate = SAMPLE_RATE

        if data.ndim > 1:
            data = data.mean(axis=1)

        CHUNK_SIZE_FOR_ANALYSIS = int(0.5 * analysis_rate)
        audio_chunk = data[:CHUNK_SIZE_FOR_ANALYSIS]

        if len(audio_chunk) == 0:
            print("Error: Audio chunk is empty.")
            return

        print(f"\nAnalyzing {len(audio_chunk)/analysis_rate:.2f} seconds of audio...")

        freq = detect_pitch(audio_chunk, analysis_rate)

        if freq > 0:
            note = freq_to_note(freq)
            print("---------------------------------------")
            print(f" Detected Note: {note}")
            print(f"   Frequency: {freq:.2f} Hz")
            print("---------------------------------------")
        else:
            print("---------------------------------------")
            print(" No clear pitch detected (or frequency outside the guitar range 60-1500 Hz).")
            print("   Try a clearer recording of a single note.")
            print("---------------------------------------")

    except Exception as e:
        print(f"\nAn error occurred during file processing: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Local Guitar Tuner (file-based or live).")
    parser.add_argument("--file", "-f", help="Path to .wav file to analyze", default=None)
    parser.add_argument("--live", "-l", action='store_true', help="Enable live pitch detection from microphone")
    args = parser.parse_args()

    if args.live:
        live_pitch_detection()
    else:
        main_file_based(args.file)
    
time.sleep(15)  # Keep the console window open for a while after execution