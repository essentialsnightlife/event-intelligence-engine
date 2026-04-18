from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException

from app.deps import get_event_analysis_service
from app.schemas.event import EventResponse
from app.services.event_analysis_service import EventAnalysisService

router = APIRouter(prefix="/events", tags=["events"])


@router.get("/{event_id}", response_model=EventResponse)
def get_event(
    event_id: str,
    service: Annotated[EventAnalysisService, Depends(get_event_analysis_service)],
) -> EventResponse:
    event = service.get_event(event_id)
    if event is None:
        raise HTTPException(status_code=404, detail="Event not found.")
    return event
