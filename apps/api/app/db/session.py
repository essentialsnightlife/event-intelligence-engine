from __future__ import annotations

from app.config import Settings
from app.db.base import EventRepository
from app.schemas.event import EventResponse


class InMemoryEventRepository:
    def __init__(self) -> None:
        self._events: dict[str, EventResponse] = {}

    def save_event(self, event: EventResponse) -> None:
        self._events[event.id] = event

    def get_event(self, event_id: str) -> EventResponse | None:
        return self._events.get(event_id)


_repository = InMemoryEventRepository()


def get_event_repository(_settings: Settings) -> EventRepository:
    return _repository
