import whisper
import os

def transcribe_lecture(audio):
    print(f"Transcribing: {audio}", flush=True)
    model = whisper.load_model("base")
    result = model.transcribe(audio)
    if os.path.exists(audio):
        os.remove(audio)
    return result["text"]
