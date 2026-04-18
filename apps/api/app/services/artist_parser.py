from __future__ import annotations

from app.utils.text_cleaning import normalize_whitespace


class ArtistParser:
    def parse(self, text: str) -> list[str]:
        artists: list[str] = []
        for raw_line in text.splitlines():
            line = normalize_whitespace(raw_line)
            if not line:
                continue
            lowered = line.lower()
            if any(
                keyword in lowered
                for keyword in ["doors", "friday", "july", "london", "brixton", "poster", "event"]
            ):
                continue
            if len(line.split()) > 5:
                continue
            artists.append(line.title())
        return list(dict.fromkeys(artists))
