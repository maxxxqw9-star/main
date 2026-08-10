"""
Pydantic schemas for Task Assignment
"""

from pydantic import BaseModel, Field
from typing import Dict, Optional


# 9 ключей задач по ТЗ
TASK_KEYS = [
    "video_hook_generator",
    "video_script_writer",
    "caption_optimizer",
    "analytics_interpreter",
    "trend_analyzer",
    "competitor_analyst",
    "content_calendar_planner",
    "engagement_booster",
    "moderation",
]


class ModelInfo(BaseModel):
    model_id: int
    model_name: str
    provider_name: str


class TaskAssignmentResponse(BaseModel):
    task_key: str
    model: Optional[ModelInfo] = None


class TaskAssignmentUpdate(BaseModel):
    assignments: Dict[str, int] = Field(
        ..., 
        description="Словарь {task_key: model_id}"
    )
