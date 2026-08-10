"""
Publications endpoints - prepare, confirm, list
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas.publication import (
    PublicationPrepareRequest,
    PublicationPrepareResponse,
    PublicationConfirmRequest,
    PublicationResponse,
)
from app.services.publication_service import PublicationService

router = APIRouter(prefix="/publications", tags=["Publications"])


@router.post("/prepare", response_model=PublicationPrepareResponse)
async def prepare_publication(
    request: PublicationPrepareRequest,
    db: Session = Depends(get_db)
):
    """Подготовить публикацию к подтверждению"""
    service = PublicationService(db)
    try:
        result = service.prepare(request)
        return result
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@router.post("/{publication_id}/confirm", response_model=PublicationResponse)
async def confirm_publication(
    publication_id: int,
    request: PublicationConfirmRequest,
    db: Session = Depends(get_db)
):
    """Подтвердить публикацию"""
    service = PublicationService(db)
    result = service.confirm(publication_id, request)
    if not result:
        raise HTTPException(status_code=404, detail="Публикация не найдена")
    return result


@router.get("", response_model=List[PublicationResponse])
async def list_publications(db: Session = Depends(get_db)):
    """Получить список всех публикаций"""
    service = PublicationService(db)
    return service.get_all()


@router.get("/{publication_id}", response_model=PublicationResponse)
async def get_publication(publication_id: int, db: Session = Depends(get_db)):
    """Получить публикацию по ID"""
    service = PublicationService(db)
    publication = service.get_by_id(publication_id)
    if not publication:
        raise HTTPException(status_code=404, detail="Публикация не найдена")
    return publication
