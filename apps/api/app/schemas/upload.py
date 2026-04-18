from pydantic import BaseModel

from app.schemas.event import EventResponse


class UploadResponse(BaseModel):
    upload_id: str
    event: EventResponse
