import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "AI Meeting Intelligence System"
    DATABASE_URL: str = "sqlite:///./meeting_system.db"
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "")
    GITHUB_TOKEN: str = os.getenv("GITHUB_TOKEN", "")
    GITHUB_ENDPOINT: str = os.getenv("GITHUB_ENDPOINT", "https://models.github.ai/inference")
    GITHUB_MODEL: str = os.getenv("GITHUB_MODEL", "openai/gpt-5")

    class Config:
        env_file = ".env"

settings = Settings()