from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    api_port: int = 8000
    supabase_url: str | None = None
    supabase_anon_key: str | None = None
    supabase_service_role_key: str | None = None
    supabase_storage_bucket: str = "posters"
    use_mock_ocr: bool = True
    use_mock_spotify: bool = True
    use_mock_artist_resolution: bool = True
    local_storage_path: str = "../../data/sample_posters/uploads"

    model_config = SettingsConfigDict(env_file=(".env", "../../.env"), extra="ignore")

    @property
    def supabase_enabled(self) -> bool:
        return bool(self.supabase_url and self.supabase_service_role_key)


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
