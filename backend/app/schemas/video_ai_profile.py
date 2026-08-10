"""
Pydantic schemas for Video AI Profile
"""

from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class VideoAIProfileBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    target_audience: Optional[str] = None
    tone_of_voice: Optional[str] = None
    content_pillars: Optional[str] = None  # JSON array
    posting_frequency: Optional[str] = None
    optimal_video_length_min: Optional[int] = None
    optimal_video_length_max: Optional[int] = None


class VideoAIProfileCreate(VideoAIProfileBase):
    pass


class VideoAIProfileUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    target_audience: Optional[str] = None
    tone_of_voice: Optional[str] = None
    content_pillars: Optional[str] = None
    posting_frequency: Optional[str] = None
    optimal_video_length_min: Optional[int] = None
    optimal_video_length_max: Optional[int] = None


class VideoAIProfileResponse(VideoAIProfileBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True
