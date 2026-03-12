import logging
import whisper
import tempfile
import os

logger = logging.getLogger(__name__)


class STTService:
    """
    Speech-to-Text Service using OpenAI Whisper (offline model)
    """

    def __init__(self):
        logger.info("Loading Whisper model (base)...")
        self.model = whisper.load_model("base")
        logger.info("Whisper model loaded successfully")

    def transcribe(self, audio_bytes) -> str:
        """
        Converts audio bytes to text
        """

        try:
            logger.info("Starting audio transcription")

            # Save bytes to temporary file
            with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as temp_audio:
                temp_audio.write(audio_bytes)
                temp_audio_path = temp_audio.name

            logger.info(f"Temporary audio saved at: {temp_audio_path}")

            # Transcribe
            result = self.model.transcribe(temp_audio_path)

            transcript_text = result["text"]

            # Cleanup
            os.remove(temp_audio_path)

            logger.info("Audio transcription completed successfully")

            return transcript_text.strip()

        except Exception as e:
            logger.error(f"STT Error: {e}")
            return ""


