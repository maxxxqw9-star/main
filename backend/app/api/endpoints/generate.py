"""
Generate endpoints - video prompt generation
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.generate import GenerateVideoPromptRequest, GenerateVideoPromptResponse
from app.services.generation_service import GenerationService

router = APIRouter(prefix="/generate", tags=["Generate"])


@router.post("/video-prompt", response_model=GenerateVideoPromptResponse)
async def generate_video_prompt(
    request: GenerateVideoPromptRequest,
    db: Session = Depends(get_db)
):
    """
    Сгенерировать промт для видео на основе входных данных.
    Использует назначенную AI модель для задачи генерации.
    """
    service = GenerationService(db)
    try:
        result = service.generate_video_prompt(request)
        return result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
