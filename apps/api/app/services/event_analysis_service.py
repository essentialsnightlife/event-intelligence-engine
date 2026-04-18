from __future__ import annotations

from datetime import datetime
from typing import Optional
from uuid import uuid4

from fastapi import UploadFile

from app.config import Settings
from app.db.session import EventRepository
from app.schemas.artist import ArtistPreviewResponse
from app.schemas.event import EventResponse
from app.schemas.upload import UploadResponse
from app.services.artist_parser import ArtistParser
from app.services.artist_resolution_service import ArtistResolutionService
from app.services.ocr_service import OCRService
from app.services.spotify_service import SpotifyService
from app.services.storage_service import StorageService
from app.utils.confidence import average_confidence


class EventAnalysisService:
    def __init__(
        self,
        repository: EventRepository,
        storage_service: StorageService,
        ocr_service: OCRService,
        artist_parser: ArtistParser,
        artist_resolution_service: ArtistResolutionService,
        spotify_service: SpotifyService,
    ):
        self.repository = repository
        self.storage_service = storage_service
        self.ocr_service = ocr_service
        self.artist_parser = artist_parser
        self.artist_resolution_service = artist_resolution_service
        self.spotify_service = spotify_service

    @classmethod
    def from_settings(
        cls, settings: Settings, repository: EventRepository
    ) -> "EventAnalysisService":
        return cls(
            repository=repository,
            storage_service=StorageService(settings),
            ocr_service=OCRService(),
            artist_parser=ArtistParser(),
            artist_resolution_service=ArtistResolutionService(),
            spotify_service=SpotifyService(),
        )

    async def process_upload(self, file: UploadFile) -> UploadResponse:
        stored_upload = await self.storage_service.save_upload(file)
        extracted_text = await self.ocr_service.extract_text(stored_upload.storage_path)
        artist_names = self.artist_parser.parse(extracted_text)
        resolved_artists = self.artist_resolution_service.resolve(artist_names)
        enriched_artists = self.spotify_service.enrich(resolved_artists)
        event_id = str(uuid4())
        event = EventResponse(
            id=event_id,
            title="Poster Draft Event",
            venue="Electric Brixton",
            city="London",
            date="2026-07-12",
            doors_time="19:30",
            summary="Mocked OCR and artist analysis for the uploaded poster.",
            poster_url=stored_upload.public_url,
            artists=enriched_artists,
            confidence=average_confidence([artist.confidence for artist in enriched_artists]),
            extracted_text=extracted_text,
            created_at=datetime.utcnow().isoformat(),
        )
        self.repository.save_event(event)
        return UploadResponse(upload_id=stored_upload.id, event=event)

    def get_event(self, event_id: str) -> Optional[EventResponse]:
        return self.repository.get_event(event_id)

    def preview_artists(self, query: str) -> ArtistPreviewResponse:
        source_text = query or "Artist Alpha\nArtist Beta\nSpecial Guest Gamma"
        parsed = self.artist_parser.parse(source_text)
        resolved = self.artist_resolution_service.resolve(parsed)
        enriched = self.spotify_service.enrich(resolved)
        return ArtistPreviewResponse(request_id=str(uuid4()), artists=enriched)
