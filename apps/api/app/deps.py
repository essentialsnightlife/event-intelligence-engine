from app.config import Settings, get_settings
from app.db.session import EventRepository, get_event_repository
from app.services.event_analysis_service import EventAnalysisService


def get_app_settings() -> Settings:
    return get_settings()


def get_repository() -> EventRepository:
    settings = get_settings()
    return get_event_repository(settings)


def get_event_analysis_service() -> EventAnalysisService:
    settings = get_settings()
    repository = get_event_repository(settings)
    return EventAnalysisService.from_settings(settings, repository)
