import numpy as np
import unittest
from scipy.io import wavfile
from src.pitch import detect_pitch, freq_to_note

class TestPitchDetection(unittest.TestCase):

    def test_detect_pitch(self):
        # Test with a known frequency (A4 = 440 Hz)
        sample_rate = 44100
        t = np.linspace(0, 1, sample_rate)
        frequency = 440.0
        audio_chunk = 0.5 * np.sin(2 * np.pi * frequency * t)

        detected_freq = detect_pitch(audio_chunk, sample_rate)
        self.assertAlmostEqual(detected_freq, frequency, delta=5)  # Allow a delta for FFT inaccuracies

    def test_freq_to_note_valid(self):
        # Test conversion of a known frequency to note
        frequency = 440.0  # A4
        note = freq_to_note(frequency)
        self.assertEqual(note, 'A4')

    def test_freq_to_note_out_of_range(self):
        # Test conversion of an out-of-range frequency
        frequency = 2000.0  # Out of range
        note = freq_to_note(frequency)
        self.assertEqual(note, 'Out of Range')

    def test_freq_to_note_silence(self):
        # Test conversion of zero frequency
        frequency = 0.0  # Silence
        note = freq_to_note(frequency)
        self.assertEqual(note, 'Silence')

if __name__ == '__main__':
    unittest.main()