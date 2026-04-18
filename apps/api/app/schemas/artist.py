from pydantic import BaseModel, Field


class ArtistCandidate(BaseModel):
    name: str
    normalized_name: str
    confidence: float = Field(ge=0.0, le=1.0)
    source: str
    spotify_id: str | None = None
    genres: list[str] = Field(default_factory=list)
    overall_confidence: float | None = None


class ArtistPreviewResponse(BaseModel):
    request_id: str
    artists: list[ArtistCandidate]
