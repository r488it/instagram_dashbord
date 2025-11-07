from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings"""

    # Instagram API
    instagram_access_token: str = ""
    instagram_user_id: str = ""

    # API Configuration
    api_host: str = "0.0.0.0"
    api_port: int = 8000
    cors_origins: List[str] = ["http://localhost:3000", "http://localhost:5173"]

    # Database
    database_url: str = "sqlite+aiosqlite:///./instagram_data.db"

    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings()
