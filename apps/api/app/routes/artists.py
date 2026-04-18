from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.deps import get_event_analysis_service
from app.schemas.artist import ArtistPreviewResponse
from app.services.event_analysis_service import EventAnalysisService

router = APIRouter(prefix="/artists", tags=["artists"])


@router.get("", response_model=ArtistPreviewResponse)
def preview_artists(
    service: Annotated[EventAnalysisService, Depends(get_event_analysis_service)],
    q: Annotated[str, Query(alias="query")] = "",
) -> ArtistPreviewResponse:
    return service.preview_artists(q)
