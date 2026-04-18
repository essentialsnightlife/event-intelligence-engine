from typing import Annotated

from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status

from app.deps import get_event_analysis_service
from app.schemas.upload import UploadResponse
from app.services.event_analysis_service import EventAnalysisService

router = APIRouter(prefix="/uploads", tags=["uploads"])


@router.post("", response_model=UploadResponse, status_code=status.HTTP_201_CREATED)
async def create_upload(
    file: Annotated[UploadFile, File(...)],
    service: Annotated[EventAnalysisService, Depends(get_event_analysis_service)],
) -> UploadResponse:
    if not file.filename:
        raise HTTPException(status_code=400, detail="Uploaded file must have a filename.")
    return await service.process_upload(file)
