from __future__ import annotations

from app.schemas.artist import ArtistCandidate


class SpotifyService:
    def enrich(self, artists: list[ArtistCandidate]) -> list[ArtistCandidate]:
        enriched: list[ArtistCandidate] = []
        for artist in artists:
            enriched.append(
                artist.model_copy(
                    update={
                        "spotify_id": f"mock-{artist.normalized_name.replace(' ', '-')}",
                        "genres": ["electronic", "indie"],
                    }
                )
            )
        return enriched
