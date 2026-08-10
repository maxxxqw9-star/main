"""
Pydantic schemas for AI Model
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class AIModelBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    model_id: str = Field(..., description="ID модели у провайдера")
    provider_id: int
    is_active: bool = True
    context_length: Optional[int] = None


class AIModelCreate(AIModelBase):
    pass


class AIModelUpdate(BaseModel):
    name: Optional[str] = None
    model_id: Optional[str] = None
    is_active: Optional[bool] = None
    context_length: Optional[int] = None


class AIModelResponse(AIModelBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
