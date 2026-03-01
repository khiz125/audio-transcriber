import subprocess
import json

from domain.audio_metadata import AudioMetadata

class FFProbeAudioMetadataRepository(AudioMetadata):

    def get_duration(self, path: str) -> float:

        cmd = [
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "json",
            path
        ]

        result = subprocess.run(cmd, capture_output=True, text=True)
        data = json.loads(result.stdout)

        return float(data["format"]["duration"])
