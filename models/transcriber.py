import whisper

# Load the Whisper model only once
model = whisper.load_model("base")

def transcribe_audio(audio_path):
    """
    Transcribe the uploaded audio using OpenAI Whisper.
    """
    result = model.transcribe(audio_path)
    return result["text"]