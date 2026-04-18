from pydantic import BaseModel, Field

from app.schemas.artist import ArtistCandidate


class EventResponse(BaseModel):
    id: str
    title: str
    venue: str
    city: str
    date: str
    doors_time: str
    summary: str
    poster_url: str
    artists: list[ArtistCandidate]
    confidence: float = Field(ge=0.0, le=1.0)
    extracted_text: str
    created_at: str
