from faster_whisper import WhisperModel
from domain.transcription import Segment, TranscriptionResult

class WhisperTranscriber:

    def __init__(self, model_size="small"):
        self.model = WhisperModel(
            model_size,
            device="auto",
            compute_type="int8"
        )

    def transcribe(self, audio_path: str) -> TranscriptionResult:
        segments, info = self.model.transcribe(audio_path)

        segment_list = []
        full_text = []
        for seg in segments:
            segment_list.append(
                Segment(
                    start=seg.start,
                    end=seg.end,
                    text=seg.text.strip()
                )
            )
            full_text.append(seg.text.strip())

        return TranscriptionResult(
            text="".join(full_text),
            language=info.language,
            segments=segment_list
        )
