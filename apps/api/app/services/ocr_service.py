from __future__ import annotations

from pathlib import Path


class OCRService:
    async def extract_text(self, file_path: str) -> str:
        stem = Path(file_path).stem.replace("-", " ").replace("_", " ")
        base_text = stem.title() if stem else "Poster"
        return (
            f"{base_text}\n"
            "Friday 12 July 2026\n"
            "Electric Brixton, London\n"
            "Doors 19:30\n"
            "Artist Alpha\n"
            "Artist Beta\n"
            "Special Guest Gamma"
        )
