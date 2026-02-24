from dataclasses import dataclass
import json

@dataclass
class Segment:
    start: float
    end: float
    text: str


@dataclass
class TranscriptionResult:
    def __init__(self, text, language, segments) -> None:
        self.text = text
        self.language = language
        self.segments = segments

    def to_text(self) -> str:
        return "\n".join([s.text for s in self.segments])

    def to_json(self) -> str:
        segments = [
            {
                "start": s.start,
                "end": s.end,
                "text": s.text,
            }
            for s in self.segments
        ]

        data = {
            "text": self.text,
            "language": self.language,
            "segments": segments,
        }
        return json.dumps(data, ensure_ascii=False, indent=2)

    def to_vtt(self):
        lines = ["WEBVTT\n"]

        for i, seg in enumerate(self.segments):
            start = self._format_time(seg.start)
            end = self._format_time(seg.end)
            lines.append(f"{start} --> {end}")
            lines.append(seg.text)
            lines.append("")

        return "\n".join(lines)

    def _format_time(self, sec) -> str:
        h = int(sec // 3600)
        m = int((sec % 3600) // 60)
        s = sec % 60
        return f"{h:02}:{m:02}:{s:06.3f}".replace(".", ",")
