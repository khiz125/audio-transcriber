from dataclasses import dataclass
import json

@dataclass
class Segment:
    start: float
    end: float
    text: str

    def __post_init__(self) -> None:

        if self.end < self.start:
            raise ValueError("end must be larger than start")
        self.text = text.strip()

    @property
    def duration(self) -> float:
        return self.end - self.start

    def shift(self, offset: float):
        self.start += offset
        self.end += offset


@dataclass
class Transcription:
    text: str = ""
    language: str = ""
    segments: List[segment] = None

    def __post_init__(self) -> None:
        if self.segments is None:
            self.segments = []

    def extend(self, other: "Transcription"):
        self.segments.extend(other.segments)
        if self.text:
            self.text += " "
        self.text += other.text

        if not self.language and other.language:
            self.language = other.language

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

    def shift_time(self, offset: float):

        for seg in self.segments:
            seg.shift(offset)

