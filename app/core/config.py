from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Literal 
from pydantic import SecretStr
from functools import lru_cache

class Settings(BaseSettings): 
    app_name: str = "Hicus"
    app_version: str = "0.1.0"
    app_description: str = "Omnichannel AI Commerce Platform" 
    app_slogan: str = "It all starts with Hi."
    app_env: Literal[
    "development",
    "testing",
    "production"
    ] = "development"

    app_debug: bool = False

    api_v1_prefix: str = "/api/v1"
    
    database_url: SecretStr | None = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
        env_ignore_empty=True
    )

@lru_cache
def get_settings() -> Settings:
    return Settings()