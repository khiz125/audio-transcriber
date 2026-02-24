from pathlib import Path
import os

class PathResolver:
    SERCH_DIRS = [
        Path.cwd(),
        Path.home() / "Desktop",
        Path.home() / "Downloads",
    ]

    @staticmethod
    def resolve(filename: str) -> Path:
        ### current path
        for d in PathResolver.SERCH_DIRS:
            p = d / filename
            if p.exists():
                return p

        win_path = PathResolver._find_windows(filename)
        if win_path:
            return win_path

        raise FileNotFoundError(f"{filename} not found")

    @staticmethod
    def _find_windows(filename: str):
        base = Path("/mnt/c/Users")
        if not base.exists():
            return None

        for user in base.iterdir():
            desktop = user / "Desktop" / filename
            if desktop.exists():
                return desktop
            
            onedrive = user / "OneDrive" / "Desktop" / filename
            if onedrive.exists():
                return onedrive

        return None
