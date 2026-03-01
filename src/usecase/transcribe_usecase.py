from infrastructure.transcriber import WhisperTranscriber
from domain.transcription import Transcription
from infrastructure.ffprobe_matadata_repository import FFProbeAudioMetadataRepository
from infrastructure.audio_splitter import AudioSplitter

class TranscribeUseCase:

    def __init__(
            self,
            transcriber: WhisperTranscriber,
            metadata_repo: FFProbeAudioMetadataRepository,
            splitter: AudioSplitter
    ):
        self.transcriber = transcriber
        self.metadata_repo = metadata_repo
        self.splitter = splitter
        self.threshold = 3600

    def _execute_chunked(self, audio_path: str):

        chunks = self.splitter.split(audio_path)

        transcription = Transcription()
        offset = 0

        for chunk in chunks:
            result = self.transcriber.transcribe(chunk)
            result.shift_time(offset)

            if not transcription.language:
                transcription.language = result.language

            transcription.extend(result)

            offset += self.metadata_repo.get_duration(chunk)

        return transcription

    def execute(self, audio_path: str) -> Transcription:

        duration = self.metadata_repo.get_duration(audio_path)

        if duration > self.threshold:
            return self._execute_chunked(audio_path)
        else:
            return self.transcriber.transcribe(audio_path)

