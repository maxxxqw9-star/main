"""
API для проверки onboarding статуса
"""
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..core.database import get_db
from ..models.ai_model import AIModel
from ..models.video_ai_profile import VideoAIProfile
from pydantic import BaseModel

router = APIRouter()


class OnboardingStatusResponse(BaseModel):
    is_llm_configured: bool
    is_video_profile_configured: bool
    is_first_prompt_generated: bool
    next_step: str


@router.get("/status", response_model=OnboardingStatusResponse)
async def get_onboarding_status(db: Session = Depends(get_db)):
    """Проверка статуса onboarding"""
    # Проверка наличия активных AI моделей
    active_models_count = db.query(AIModel).filter(AIModel.is_active == True).count()
    is_llm_configured = active_models_count > 0
    
    # Проверка наличия активных видео профилей
    active_profiles_count = db.query(VideoAIProfile).filter(VideoAIProfile.is_active == True).count()
    is_video_profile_configured = active_profiles_count > 0
    
    # Для MVP считаем что первый промт еще не сгенерирован
    is_first_prompt_generated = False
    
    # Определение следующего шага
    if not is_llm_configured:
        next_step = "Настройте AI провайдеров и модели в разделе /models"
    elif not is_video_profile_configured:
        next_step = "Добавьте видео профили в разделе /video-profiles"
    else:
        next_step = "Перейдите к генерации промта в разделе /generate"
    
    return OnboardingStatusResponse(
        is_llm_configured=is_llm_configured,
        is_video_profile_configured=is_video_profile_configured,
        is_first_prompt_generated=is_first_prompt_generated,
        next_step=next_step,
    )
