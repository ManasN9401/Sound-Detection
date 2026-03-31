import sounddevice as sd
import soundfile as sf
import whisper
import keyboard
import numpy as np
import os
from colorama import Fore

try:
    import speech_recognition as sr
except ImportError:
    online = False
    import whisper
else:
    online = True

DEVICE_INDEX = 12
info = sd.query_devices(DEVICE_INDEX)
SAMPLE_RATE = int(info["default_samplerate"])
CHANNELS = 1
FILENAME = "recorded.wav"
WHISPER_MODEL = "small"
HOTKEY = "F9"


sd.default.device = (DEVICE_INDEX, None)
sd.default.samplerate = SAMPLE_RATE

is_recording = False
recorded_frames = []       # will store NumPy chunks

def audio_callback(indata, frames, time, status):
    """Called automatically for each audio block."""
    if status:
        print("Status:", status)
    if is_recording:
        # store a copy so the buffer doesn't get overwritten
        recorded_frames.append(indata.copy())

def toggle_recording():
    """Hotkey handler: start or stop recording."""
    global is_recording, recorded_frames

    if not is_recording:
        # start recording
        print("\n<" + Fore.WHITE + "-"*49 + ">")
        print(f"{Fore.LIGHTBLUE_EX}\n▶ Recording started (press {Fore.LIGHTGREEN_EX}{HOTKEY}{Fore.LIGHTBLUE_EX} again to stop)...")
        recorded_frames = []
        is_recording = True
    else:
        # stop recording
        is_recording = False
        print(f"\n{Fore.LIGHTBLUE_EX}⏹ Recording stopped. Saving and transcribing...\n")

        if recorded_frames:
            audio = np.concatenate(recorded_frames, axis=0)
            sf.write(FILENAME, audio, SAMPLE_RATE)
            # print(f"Saved recording to {FILENAME}")

            print(f"{Fore.WHITE}<{'TRANSCRIPTION'.center(48, '-')}>\n")
            if online:
                text = onlineAPItranscription(FILENAME)
            else:
                result = offlineWhisperTranscribe(FILENAME)
                text = result["text"]
            print(text[0].upper()+ text[1:] + ".")

            
            print("\n<" + Fore.WHITE + "-"*49 + ">")
            
            if text in ['exit', 'quit']:
                os._exit(0)
        else:
            print(f"{Fore.RED}No audio captured.")

def offlineWhisperTranscribe(filename):
    print(f"{Fore.LIGHTGREEN_EX}Loading Whisper model (first time may be slow)...")
    model = whisper.load_model(WHISPER_MODEL)
    print("Transcribing...")
    result = model.transcribe(filename, language="en")
    return result

def onlineAPItranscription(filename):
    r = sr.Recognizer()
    with sr.AudioFile(filename) as source:
        audio_data = r.record(source)

    # Uses Google’s free Web Speech API
    try:
        text = r.recognize_google(audio_data, language="en-US")
        return text
    except sr.UnknownValueError:
        return f"{Fore.RED}[Could not understand audio]"
    except sr.RequestError as e:
        return f"[{Fore.RED}API request error: {e}]"

if __name__ == "__main__":
    print(Fore.LIGHTGREEN_EX + "-< Calibration Complete >-")
    print(f"{Fore.WHITE}Press {Fore.LIGHTGREEN_EX}{HOTKEY}{Fore.WHITE} to start/stop recording. Press {Fore.LIGHTGREEN_EX}ESC{Fore.WHITE} to quit.")

    # open an input stream that keeps calling audio_callback
    with sd.InputStream(samplerate=SAMPLE_RATE,
                        channels=CHANNELS,
                        device=DEVICE_INDEX,
                        callback=audio_callback):

        # register the hotkey
        keyboard.add_hotkey(HOTKEY, toggle_recording)

        # block until ESC is pressed
        keyboard.wait("esc")

    print(f"{Fore.RED}Exiting.")
