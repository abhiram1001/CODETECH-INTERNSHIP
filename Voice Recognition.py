# Simulated Speech Recognition (no external libraries)

def transcribe_file(path):
    # Fake recognition: just returns a fixed string
    return f"[Simulated transcript of {path}] Hello, this is a demo of speech recognition."

if __name__ == "__main__":
    audio_path = "hello.wav"   # just a placeholder filename
    print("Transcription:", transcribe_file(audio_path))

