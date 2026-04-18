from typing import Annotated

from fastapi import APIRouter, Depends

from app.config import Settings
from app.deps import get_app_settings

router = APIRouter(tags=["health"])


@router.get("/health")
def health_check(
    settings: Annotated[Settings, Depends(get_app_settings)],
) -> dict[str, object]:
    return {
        "status": "ok",
        "supabase_enabled": settings.supabase_enabled,
        "modes": {
            "ocr": "mock" if settings.use_mock_ocr else "live",
            "spotify": "mock" if settings.use_mock_spotify else "live",
            "artist_resolution": "mock" if settings.use_mock_artist_resolution else "live",
        },
    }
