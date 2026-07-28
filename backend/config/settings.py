from functools import lru_cache

class Settings:
    project_name = "INTERNATIONAL STUDENT GOVERNACE PROJECT"
    version = "0.10"
    db_path = "sqlite+aiosqlite:///./app.db"

@lru_cache
def get_settings() -> Settings:
    return Settings()