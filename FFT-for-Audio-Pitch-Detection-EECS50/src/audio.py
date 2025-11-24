import numpy as np
import sounddevice as sd
from scipy.signal import get_window
from pitch import detect_pitch

# Constants
SAMPLE_RATE = 44100  # Hz
CHUNK_SIZE = 1024     # Number of samples per audio chunk

def audio_callback(indata, frames, time, status):
    """Callback function to process audio input from the microphone."""
    if status:
        print(status)
    audio_chunk = indata[:, 0]  # Use the first channel if stereo
    freq = detect_pitch(audio_chunk, SAMPLE_RATE)
    
    if freq > 0:
        note = freq_to_note(freq)
        print(f"Detected Note: {note}, Frequency: {freq:.2f} Hz")
    else:
        print("No clear pitch detected.")

def start_live_detection():
    """Start live pitch detection using microphone input."""
    print("Starting live pitch detection...")
    with sd.InputStream(callback=audio_callback, channels=1, samplerate=SAMPLE_RATE, blocksize=CHUNK_SIZE):
        sd.sleep(100000)  # Keep the stream open for a while

if __name__ == "__main__":
    start_live_detection()