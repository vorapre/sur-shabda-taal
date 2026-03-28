"""Speech-to-text service for extracting text from audio/video files."""


# Language codes for Whisper
WHISPER_LANGS = {
    "san": "sa",      # Sanskrit (limited support)
    "hin": "hi",      # Hindi
    "tam": "ta",      # Tamil
    "tel": "te",      # Telugu
    "ben": "bn",      # Bengali
    "kan": "kn",      # Kannada
    "mal": "ml",      # Malayalam
    "guj": "gu",      # Gujarati
    "pan": "pa",      # Punjabi
    "mar": "mr",      # Marathi
    "eng": "en",      # English
}


def extract_text_from_audio(file_path: str, language: str = "hin") -> dict:
    """
    Extract text from an audio or video file using Whisper.

    Args:
        file_path: Path to the audio/video file
        language: Language code (e.g., 'hin' for Hindi)

    Returns:
        dict with 'text' and optional 'metadata'
    """
    try:
        import whisper
    except ImportError:
        raise RuntimeError(
            "Whisper not installed. Install with: pip install openai-whisper"
        )

    lang_code = WHISPER_LANGS.get(language, language)

    model = whisper.load_model("base")
    result = model.transcribe(file_path, language=lang_code)

    segments = result.get("segments", [])
    segment_data = [
        {
            "start": seg["start"],
            "end": seg["end"],
            "text": seg["text"].strip(),
        }
        for seg in segments
    ]

    return {
        "text": result["text"].strip(),
        "metadata": {
            "language": result.get("language", lang_code),
            "segments": segment_data,
            "segment_count": len(segment_data),
        },
    }
