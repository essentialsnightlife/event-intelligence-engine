from dataclasses import dataclass


@dataclass(slots=True)
class ArtistResolution:
    name: str
    normalized_name: str
    confidence: float
