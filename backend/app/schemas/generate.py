"""
Pydantic schemas for Generate Video Prompt
"""

from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List


class GenerateVideoPromptRequest(BaseModel):
    """Запрос на генерацию промта для видео"""
    video_topic: str = Field(..., description="Тема видео")
    target_audience: Optional[str] = None
    tone_of_voice: Optional[str] = None
    video_length_seconds: Optional[int] = Field(None, ge=5, le=180)
    include_hooks: bool = True
    include_cta: bool = True
    keywords: Optional[List[str]] = None
    template_key: Optional[str] = None
    custom_variables: Optional[Dict[str, Any]] = None


class GeneratedContent(BaseModel):
    hook: Optional[str] = None
    script: Optional[str] = None
    caption: Optional[str] = None
    hashtags: Optional[List[str]] = None
    visual_cues: Optional[List[str]] = None


class GenerateVideoPromptResponse(BaseModel):
    """Ответ с сгенерированным промтом"""
    success: bool
    model_used: str
    prompt_template_key: str
    generated_content: GeneratedContent
    raw_response: str
    tokens_used: int
    processing_time_ms: float
