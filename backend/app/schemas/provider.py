"""
Pydantic схемы для AI провайдеров
"""
from pydantic import BaseModel, Field, HttpUrl
from typing import Optional, List
from ..models.ai_provider import ProviderType, APIKeySource


class ProviderBase(BaseModel):
    """Базовая схема провайдера"""
    name: str = Field(..., min_length=1, max_length=255, description="Название провайдера")
    type: ProviderType = Field(..., description="Тип провайдера")
    base_url: str = Field(..., description="Базовый URL API")
    timeout: int = Field(default=30, ge=1, le=300, description="Таймаут в секундах")
    is_active: bool = Field(default=True, description="Активен ли провайдер")
    notes: Optional[str] = Field(None, description="Заметки")


class ProviderCreate(ProviderBase):
    """Схема создания провайдера"""
    api_key_source: APIKeySource = Field(default=APIKeySource.DATABASE, description="Источник API ключа")
    api_key_env: Optional[str] = Field(None, description="Имя переменной окружения для API ключа")
    api_key: Optional[str] = Field(None, description="API ключ (будет зашифрован)")


class ProviderUpdate(BaseModel):
    """Схема обновления провайдера"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    base_url: Optional[str] = Field(None)
    api_key_source: Optional[APIKeySource] = None
    api_key_env: Optional[str] = None
    api_key: Optional[str] = Field(None, description="Новый API ключ (будет зашифрован)")
    timeout: Optional[int] = Field(None, ge=1, le=300)
    is_active: Optional[bool] = None
    notes: Optional[str] = None


class ProviderResponse(ProviderBase):
    """Схема ответа провайдера"""
    id: int
    api_key_source: APIKeySource
    api_key_env: Optional[str] = None
    
    class Config:
        from_attributes = True


class ProviderListResponse(BaseModel):
    """Схема списка провайдеров с пагинацией"""
    items: List[ProviderResponse]
    total: int
    skip: int
    limit: int
