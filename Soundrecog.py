#------ Sound Detection -------#

try:
    import SpeechRecognition as sr
except ImportError:
    online = False
    import whisper
else:
    online = True
    
if online:
    print('Online')
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Say something...")
        audio = r.listen(source)

    try:
        text = r.recognize_google(audio)
        print("You said:", text)
    except Exception as e:
        print("Error:", e)
else:
    print('Offline')
    import psutil
    from cpuinfo import get_cpu_info
    import GPUtil

    def system_can_run_whisper():
        # --- RAM ---
        ram_gb = psutil.virtual_memory().total / (1024**3)
        if ram_gb < 6:
            return False, "Not enough RAM"

        # --- CPU ---
        cpu = get_cpu_info()
        cores = psutil.cpu_count(logical=True)
        if cores < 6:
            return False, "Not enough CPU threads"

        # CPU speed (Hz)
        try:
            hz = cpu["hz_advertised"][0] if isinstance(cpu["hz_advertised"], tuple) else cpu["hz_advertised"]
            ghz = hz / 1e9
        except:
            ghz = 2.0  # fallback

        if ghz < 2.2:
            return False, "CPU too slow"

        # --- GPU ---
        gpus = GPUtil.getGPUs()
        if len(gpus) > 0:
            # If any GPU has >= 2GB VRAM, good for whisper small/base
            for gpu in gpus:
                if gpu.memoryTotal >= 2000:
                    return True, "GPU available"
            # Otherwise CPU-only fallback
            return True, "CPU OK but weak GPU"
        else:
            # No GPU, rely on CPU only
            if cores >= 8 and ghz >= 2.5:
                return True, "Strong CPU (no GPU)"
            return False, "No GPU and CPU weak"

    def choose_engine():
        ok, reason = system_can_run_whisper()
        if ok:
            return "whisper", reason
        else:
            return "vosk", f"Falling back to Vosk: {reason}"


    # Example usage
    engine, message = choose_engine()
    print(f"Selected engine: {engine}")
    print(f"Reason: {message}")
