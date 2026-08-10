"""
Pydantic schemas for Prompt Template
"""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any
from datetime import datetime


class PromptTemplateBase(BaseModel):
    key: str = Field(..., min_length=1, max_length=100)
    name: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    system_prompt: str = Field(..., min_length=1)
    is_active: bool = True


class PromptTemplateCreate(PromptTemplateBase):
    pass


class PromptTemplateUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    system_prompt: Optional[str] = None
    is_active: Optional[bool] = None


class PromptTemplateResponse(PromptTemplateBase):
    id: int
    version: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class PromptTemplateVersionResponse(BaseModel):
    id: int
    template_id: int
    version: int
    system_prompt: str
    created_at: datetime

    class Config:
        from_attributes = True


class PromptTemplateRollbackRequest(BaseModel):
    version_id: int


class PromptTemplateTestRequest(BaseModel):
    variables: Dict[str, Any] = Field(default_factory=dict)


class PromptTemplateTestResponse(BaseModel):
    rendered_prompt: str
    variables_used: list[str]
