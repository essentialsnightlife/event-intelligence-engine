from __future__ import annotations

from app.schemas.artist import ArtistCandidate
from app.utils.confidence import average_confidence


class ArtistResolutionService:
    def resolve(self, names: list[str]) -> list[ArtistCandidate]:
        resolved: list[ArtistCandidate] = []
        for index, name in enumerate(names):
            confidence = max(0.55, 0.9 - index * 0.08)
            resolved.append(
                ArtistCandidate(
                    name=name,
                    normalized_name=name.lower(),
                    confidence=confidence,
                    source="mock-resolution",
                )
            )
        overall = average_confidence([artist.confidence for artist in resolved])
        if resolved:
            resolved[0].overall_confidence = overall
        return resolved
