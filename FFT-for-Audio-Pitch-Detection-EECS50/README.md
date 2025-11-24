# FFT for Audio Pitch Detection

This project implements a guitar tuner that detects pitch from audio input. It currently supports both file-based analysis and live pitch detection using a microphone.

## Project Structure

```
FFT-for-Audio-Pitch-Detection-EECS50
├── main.py               # Entry point for the application
├── requirements.txt      # Dependencies for the project
├── README.md             # Project documentation
├── src
│   ├── audio.py          # Handles audio input from the microphone
│   ├── pitch.py          # Contains pitch detection logic
│   └── live.py           # Integrates audio input and pitch detection for live analysis
├── tests
│   └── test_pitch.py     # Unit tests for pitch detection functionality
└── .vscode
    └── launch.json       # Debugging configuration settings
```

## Setup Instructions

1. **Clone the repository**:
   ```
   git clone <repository-url>
   cd FFT-for-Audio-Pitch-Detection-EECS50
   ```

2. **Install dependencies**:
   Ensure you have Python installed, then run:
   ```
   pip install -r requirements.txt
   ```

## Usage

### File-Based Analysis

To analyze a .wav file, run the following command:
```
python main.py --file <path-to-your-wav-file>
```

### Live Pitch Detection

To use the live pitch detection feature, modifications will be made to `main.py` to capture audio from the microphone. The integration will be handled in `src/live.py`.

## Contributing

Feel free to submit issues or pull requests for improvements or bug fixes.

## License

This project is licensed under the MIT License.