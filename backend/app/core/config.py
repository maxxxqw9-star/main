"""
Конфигурация приложения
Загрузка переменных окружения и настроек
"""
import os
from pydantic_settings import BaseSettings
from typing import List, Optional
from functools import lru_cache


class Settings(BaseSettings):
    """Настройки приложения"""
    
    # Database
    DATABASE_URL: str = "postgresql://postgres:postgres@localhost:5432/ai_video_prompt"
    
    # Security
    APP_SECRET: str = "change_this_secret_key_in_production_min_32_chars"
    ADMIN_PASSWORD: str = "change_me"
    JWT_EXPIRE_MINUTES: int = 60 * 24  # 24 часа
    
    # URLs
    FRONTEND_URL: str = "http://localhost:3000"
    BACKEND_URL: str = "http://localhost:8000"
    
    # Storage
    STORAGE_PATH: str = "./storage"
    
    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:3000"]
    
    # AI Provider Keys (examples)
    OPENAI_API_KEY: Optional[str] = None
    ANTHROPIC_API_KEY: Optional[str] = None
    GOOGLE_API_KEY: Optional[str] = None
    OLLAMA_BASE_URL: Optional[str] = "http://localhost:11434"
    
    # App settings
    DEBUG: bool = True
    PROJECT_NAME: str = "AI Video Prompt & Analytics Engine"
    VERSION: str = "1.0.0"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """Получить кэшированные настройки"""
    return Settings()


settings = get_settings()
