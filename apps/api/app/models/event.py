from dataclasses import dataclass


@dataclass(slots=True)
class EventDraft:
    id: str
    title: str
    venue: str
    city: str
    date: str
