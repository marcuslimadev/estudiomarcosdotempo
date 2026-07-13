from functools import lru_cache
from pathlib import Path

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_env: str = "development"
    app_host: str = "127.0.0.1"
    app_port: int = 8000
    database_url: str = Field(
        default="mysql+asyncmy://marcos_studio:change-me@127.0.0.1:3306/"
        "marcos_do_tempo?charset=utf8mb4"
    )
    database_test_url: str | None = None
    sql_echo: bool = False
    storage_root: Path = Path("storage")
    worker_id: str = "local-worker-1"


@lru_cache
def get_settings() -> Settings:
    return Settings()
