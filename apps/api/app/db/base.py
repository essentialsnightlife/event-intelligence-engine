from __future__ import annotations

from typing import Protocol

from app.schemas.event import EventResponse


class EventRepository(Protocol):
    def save_event(self, event: EventResponse) -> None: ...

    def get_event(self, event_id: str) -> EventResponse | None: ...
