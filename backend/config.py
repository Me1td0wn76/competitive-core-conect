from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    # Database settings
    DATABASE_URL: str = "mysql+pymysql://homestay:homestay_password@db:3306/homestay_db"
    
    # JWT settings
    SECRET_KEY: str = "your-secret-key-change-this-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # LM Studio settings
    LM_STUDIO_API_BASE: str = "http://lmstudio:1234/v1"
    LM_STUDIO_MODEL: str = "gpt-oss-20b"

    class Config:
        env_file = ".env"


settings = Settings()
