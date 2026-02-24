from infrastructure.transcriber import WhisperTranscriber
from domain.transcription import TranscriptionResult

class TranscribeUseCase:

    def __init__(self, transcriber: WhisperTranscriber):
        self.transcriber = transcriber

    def execute(self, audio_path: str) -> TranscriptionResult:
        return self.transcriber.transcribe(audio_path)
