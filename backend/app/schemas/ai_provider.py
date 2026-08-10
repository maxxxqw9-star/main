"""
Pydantic schemas for AI Provider
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class AIProviderBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    provider_type: str = Field(..., description="openai, ollama, custom_http")
    base_url: Optional[str] = None
    is_active: bool = True


class AIProviderCreate(AIProviderBase):
    api_key: Optional[str] = None


class AIProviderUpdate(BaseModel):
    name: Optional[str] = None
    provider_type: Optional[str] = None
    base_url: Optional[str] = None
    api_key: Optional[str] = None
    is_active: Optional[bool] = None


class AIProviderResponse(AIProviderBase):
    id: int
    api_key_masked: str
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
