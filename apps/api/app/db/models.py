from typing import TypedDict


class EventRecord(TypedDict):
    id: str
    title: str
    venue: str
    city: str
    date: str
