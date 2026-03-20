import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROCESSING_ENGINE_URL: str = os.getenv("PROCESSING_ENGINE_URL", "http://localhost:8001")

    FRONTEND_URL: str = os.getenv("FRONTEND_URL", "http://localhost:4200")

settings = Settings()