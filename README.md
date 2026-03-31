# Sound Detection

A collection of Python scripts for audio recording and speech-to-text transcription, supporting both online (Google Speech API) and offline (OpenAI Whisper) modes.

## Files

| Script | Description |
|--------|-------------|
| `SimpleSound.py` | Basic recorder with fixed-duration capture and transcription |
| `Soundrecog.py` | System capability checker that selects between Whisper and Vosk engines |
| `Transcribe.py` | Advanced hotkey-driven recorder with continuous streaming and colored output |

## Features

- **Online mode**: Uses Google Speech Recognition API via `speech_recognition`
- **Offline mode**: Uses OpenAI Whisper for local transcription
- **Hotkey control**: Press F9 to start/stop recording (Transcribe.py)
- **System detection**: Automatically checks CPU, RAM, and GPU to determine optimal engine

## Requirements

- Python 3.8+
- Audio input device (microphone)

### Dependencies

```
sounddevice
soundfile
keyboard
numpy
colorama
py-cpuinfo
gputil
whisper
SpeechRecognition
```

Install with:
```bash
pip install sounddevice soundfile keyboard numpy colorama py-cpuinfo gputil openai-whisper SpeechRecognition
```

## Usage

### SimpleSound.py
Prompts for recording duration, captures audio, and transcribes:
```bash
python SimpleSound.py
```

### Soundrecog.py
Analyzes system resources and recommends an engine:
```bash
python Soundrecog.py
```

### Transcribe.py
Runs a background audio stream with hotkey controls:
- **F9**: Toggle recording
- **ESC**: Exit
```bash
python Transcribe.py
```

## Configuration

Edit `DEVICE_INDEX` in the scripts to match your microphone:
```python
DEVICE_INDEX = 12  # Change to your device ID
```

To find available devices:
```python
import sounddevice as sd
print(sd.query_devices())
```

## Notes

- Whisper model sizes: `tiny`, `base`, `small`, `medium`, `large` (larger = more accurate but slower)
- Offline transcription requires more system resources (RAM, CPU threads, optional GPU)
- Online mode requires an internet connection
