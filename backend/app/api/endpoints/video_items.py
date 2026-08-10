"""
Video Items endpoints - CRUD and file upload
"""

from fastapi import APIRouter, Depends, HTTPException, status, UploadFile, File
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas.video_item import VideoItemResponse, VideoItemUpdate
from app.services.video_item_service import VideoItemService

router = APIRouter(prefix="/videos", tags=["Video Items"])


@router.get("", response_model=List[VideoItemResponse])
async def list_videos(db: Session = Depends(get_db)):
    """Получить список всех видео элементов"""
    service = VideoItemService(db)
    return service.get_all()


@router.post("", response_model=VideoItemResponse, status_code=status.HTTP_201_CREATED)
async def create_video(
    title: str,
    db: Session = Depends(get_db)
):
    """Создать новый видео элемент"""
    service = VideoItemService(db)
    return service.create(title=title)


@router.get("/{video_id}", response_model=VideoItemResponse)
async def get_video(video_id: int, db: Session = Depends(get_db)):
    """Получить видео элемент по ID"""
    service = VideoItemService(db)
    video = service.get_by_id(video_id)
    if not video:
        raise HTTPException(status_code=404, detail="Видео не найдено")
    return video


@router.put("/{video_id}", response_model=VideoItemResponse)
async def update_video(
    video_id: int,
    request: VideoItemUpdate,
    db: Session = Depends(get_db)
):
    """Обновить видео элемент"""
    service = VideoItemService(db)
    video = service.update(video_id, request)
    if not video:
        raise HTTPException(status_code=404, detail="Видео не найдено")
    return video


@router.delete("/{video_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_video(video_id: int, db: Session = Depends(get_db)):
    """Удалить видео элемент"""
    service = VideoItemService(db)
    if not service.delete(video_id):
        raise HTTPException(status_code=404, detail="Видео не найдено")


@router.post("/{video_id}/upload")
async def upload_video_file(
    video_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    """Загрузить файл для видео элемента"""
    service = VideoItemService(db)
    result = service.upload_file(video_id, file)
    if not result:
        raise HTTPException(status_code=404, detail="Видео не найдено")
    return result
