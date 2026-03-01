from faster_whisper import WhisperModel

class Transcriber:
    def __init__(self):
        self.model = WhisperModel(
            "large-v2",
            device="cuda",
            compute_type="float16"
        )

    def transcribe(self, file_path: str):
        segments, info = self.model.transcribe(
            file_path,
            beam_size=5,
            language=None
        )

        result = []
        for seg in segments:
            result.append({
                "start": seg.start,
                "end": seg.end,
                "text": seg.text
            })

        return {
            "langage": info.language,
            "segments": result
        }

_transcriber = Transcriber()

def get_transcriber():
    return _transcriber
