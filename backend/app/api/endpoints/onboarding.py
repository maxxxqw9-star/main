"""
Onboarding status endpoint
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.ai_provider import AIProvider

router = APIRouter(prefix="/onboarding", tags=["Onboarding"])


@router.get("/status")
async def get_onboarding_status(db: Session = Depends(get_db)):
    """
    Проверяет статус онбординга.
    Возвращает True, если настроен хотя бы один активный AI провайдер.
    """
    active_provider = db.query(AIProvider).filter(
        AIProvider.is_active == True
    ).first()
    
    return {"is_completed": active_provider is not None}
