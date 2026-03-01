from pathlib import Path
import subprocess
from typing import List

class AudioSplitter:

    def split(self, path: str, segment_seconds: int = 600) -> List[str]:

        ext = Path(path).suffix
        output_dir = Path("chunk")
        output_dir.mkdir(exist_ok=True)

        pattern = str(output_dir / f"chunk_%03d{ext}")

        subprocess.run([
            "ffmpeg",
            "-i", path,
            "-f", "segment",
            "-segment_time", str(segment_seconds),
            "-c", "copy",
            pattern
        ])

        return [str(p) for p in sorted(output_dir.glob("chunk_*.wav"))]
