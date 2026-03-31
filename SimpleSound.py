import sounddevice as sd
import soundfile as sf
import keyboard
import numpy as np

try:
    import speech_recognition as sr
except ImportError:
    online = False
    import whisper
else:
    online = True


DEVICE_INDEX = 12           
info = sd.query_devices(DEVICE_INDEX)
SAMPLE_RATE = int(info['default_samplerate'])
CHANNELS = 1
FILENAME = "recording.wav"
HOTKEY = 'F9'

sd.default.device = (DEVICE_INDEX, None)
sd.default.samplerate = SAMPLE_RATE

is_recording = False
recorded_frames = []  

def record_audio(duration=5):
    print(f"Recording active for {duration} seconds")
    audio = sd.rec(
        int(duration * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=CHANNELS,
        dtype='float32',
        device=DEVICE_INDEX
    )
    sd.wait()
    sf.write(FILENAME, audio, SAMPLE_RATE)
    print(f"Saved recording to {FILENAME}")


def onlineAPItranscription(filename):
    r = sr.Recognizer()
    with sr.AudioFile(filename) as source:
        audio_data = r.record(source)

    # Uses Google’s free Web Speech API
    try:
        text = r.recognize_google(audio_data, language="en-US")
        return text
    except sr.UnknownValueError:
        return "[Could not understand audio]"
    except sr.RequestError as e:
        return f"[API request error: {e}]"

def offlineWhisperTranscription(filename):
    # model sizes: tiny, base, small, medium, large
    print("Loading Whisper model (this may take a bit the first time)...")
    model = whisper.load_model("small")
    print("Transcribing...")
    result = model.transcribe(filename, language="en")
    return result["text"]

if __name__ == "__main__":
    while True:
        seconds = int(input("How many seconds do you want to record? "))
        record_audio(seconds)
        print("Converting speech to text...")
        if online:
            text = onlineAPItranscription(FILENAME)
        else:
            text = offlineWhisperTranscription(FILENAME)
        print("Transcription:")
        print(text)
