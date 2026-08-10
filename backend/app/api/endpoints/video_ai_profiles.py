"""
Video AI Profiles endpoints - CRUD operations
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas.video_ai_profile import VideoAIProfileCreate, VideoAIProfileUpdate, VideoAIProfileResponse
from app.services.video_ai_profile_service import VideoAIProfileService

router = APIRouter(prefix="/video-ai-profiles", tags=["Video AI Profiles"])


@router.get("", response_model=List[VideoAIProfileResponse])
async def list_profiles(db: Session = Depends(get_db)):
    """Получить список всех видео профилей"""
    service = VideoAIProfileService(db)
    return service.get_all()


@router.post("", response_model=VideoAIProfileResponse, status_code=status.HTTP_201_CREATED)
async def create_profile(
    request: VideoAIProfileCreate,
    db: Session = Depends(get_db)
):
    """Создать новый видео профиль"""
    service = VideoAIProfileService(db)
    return service.create(request)


@router.get("/{profile_id}", response_model=VideoAIProfileResponse)
async def get_profile(profile_id: int, db: Session = Depends(get_db)):
    """Получить видео профиль по ID"""
    service = VideoAIProfileService(db)
    profile = service.get_by_id(profile_id)
    if not profile:
        raise HTTPException(status_code=404, detail="Профиль не найден")
    return profile


@router.put("/{profile_id}", response_model=VideoAIProfileResponse)
async def update_profile(
    profile_id: int,
    request: VideoAIProfileUpdate,
    db: Session = Depends(get_db)
):
    """Обновить видео профиль"""
    service = VideoAIProfileService(db)
    profile = service.update(profile_id, request)
    if not profile:
        raise HTTPException(status_code=404, detail="Профиль не найден")
    return profile


@router.delete("/{profile_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_profile(profile_id: int, db: Session = Depends(get_db)):
    """Удалить видео профиль"""
    service = VideoAIProfileService(db)
    if not service.delete(profile_id):
        raise HTTPException(status_code=404, detail="Профиль не найден")
