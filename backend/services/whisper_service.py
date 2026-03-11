import whisper

# Load the model at startup to avoid reloading per request
model = whisper.load_model("base")

def transcribe_audio(file_path: str) -> dict:
    """
    Transcribes the audio file and returns segments and full text.
    """
    result = model.transcribe(file_path)
    
    transcripts = []
    for segment in result.get("segments", []):
        transcripts.append({
            "speaker": "Speaker", # Replace with pyannote.audio logic later
            "timestamp": f"{int(segment['start'] // 60):02d}:{int(segment['start'] % 60):02d}",
            "text": segment["text"].strip()
        })
        
    return {
        "transcripts": transcripts,
        "full_text": result["text"]
    }