import numpy as np
import sounddevice as sd
import time
from src.audio import get_audio_chunk
from src.pitch import detect_pitch, freq_to_note

# Constants
SAMPLE_RATE = 44100  # Hz
CHUNK_SIZE = 1024     # Number of samples per audio chunk

def live_pitch_detection():
    """Continuously detect pitch from microphone input."""
    print("Live Pitch Detection (Press Ctrl+C to stop)")

    try:
        while True:
            audio_chunk = get_audio_chunk(CHUNK_SIZE, SAMPLE_RATE)
            if audio_chunk is not None:
                freq = detect_pitch(audio_chunk, SAMPLE_RATE)
                if freq > 0:
                    note = freq_to_note(freq)
                    print(f"Detected Note: {note}, Frequency: {freq:.2f} Hz")
                else:
                    print("No clear pitch detected.")
            time.sleep(0.1)  # Small delay to prevent overwhelming the console

    except KeyboardInterrupt:
        print("\nLive pitch detection stopped.")

if __name__ == "__main__":
    live_pitch_detection()