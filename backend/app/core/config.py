import os
from pydantic_settings import BaseSettings
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseSettings):
    """
    Application Configuration settings.
    Follows Singleton-like pattern via dependency injection.
    """
    PROJECT_NAME: str = "Scholarship Agent"
    API_V1_STR: str = "/api/v1"
    
    # LLM Settings
    GOOGLE_API_KEY: Optional[str] = None
    OPENAI_API_KEY: Optional[str] = None
    
    # Vector DB Settings
    VECTOR_DB_PATH: str = "data/faiss_index"
    
    # CORS Settings
    BACKEND_CORS_ORIGINS: list[str] = ["http://localhost:5173", "http://localhost:3000"]
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
