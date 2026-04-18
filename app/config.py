from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    APP_NAME: str = "PDF Extractor Lite"
    DEBUG: bool = False
    MAX_FILE_SIZE_MB: int = 20
    TEMP_DIR: str = "/tmp/pdf_extractor"

    class Config:
        env_file = ".env"
        case_sensitive = True

@lru_cache()
def get_settings() -> Settings:
    return Settings()