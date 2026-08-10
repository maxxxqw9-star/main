"""
Settings endpoints - application settings
"""

from fastapi import APIRouter, Depends
from pydantic import BaseModel

router = APIRouter(prefix="/settings", tags=["Settings"])


class AppSettings(BaseModel):
    app_name: str = "AI Video Prompt & Analytics Engine"
    version: str = "1.0.0"
    features: list[str] = [
        "ai_providers",
        "ai_models",
        "task_assignments",
        "video_profiles",
        "prompt_templates",
        "video_generation",
        "analytics",
        "insights",
        "publications",
    ]


@router.get("", response_model=AppSettings)
async def get_settings():
    """Получить настройки приложения"""
    return AppSettings()
