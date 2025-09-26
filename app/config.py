from pydantic import BaseModel
from functools import lru_cache
import os

class Settings(BaseModel):
    app_env: str = os.getenv("APP_ENV", "dev")
    database_url: str = os.getenv("DATABASE_URL", "sqlite+aiosqlite:///./app.db")
    storage_root: str = os.getenv("STORAGE_ROOT", "./storage")  # <--- add this

@lru_cache
def get_settings() -> Settings:
    return Settings()
