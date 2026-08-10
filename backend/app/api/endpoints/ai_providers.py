"""
AI Providers endpoints - CRUD operations
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.models.ai_provider import AIProvider
from app.schemas.ai_provider import AIProviderCreate, AIProviderUpdate, AIProviderResponse
from app.services.ai_provider_service import AIProviderService

router = APIRouter(prefix="/ai/providers", tags=["AI Providers"])


@router.get("", response_model=List[AIProviderResponse])
async def list_providers(db: Session = Depends(get_db)):
    """Получить список всех AI провайдеров"""
    service = AIProviderService(db)
    return service.get_all()


@router.post("", response_model=AIProviderResponse, status_code=status.HTTP_201_CREATED)
async def create_provider(
    request: AIProviderCreate,
    db: Session = Depends(get_db)
):
    """Создать нового AI провайдера"""
    service = AIProviderService(db)
    return service.create(request)


@router.get("/{provider_id}", response_model=AIProviderResponse)
async def get_provider(provider_id: int, db: Session = Depends(get_db)):
    """Получить AI провайдера по ID"""
    service = AIProviderService(db)
    provider = service.get_by_id(provider_id)
    if not provider:
        raise HTTPException(status_code=404, detail="Провайдер не найден")
    return provider


@router.put("/{provider_id}", response_model=AIProviderResponse)
async def update_provider(
    provider_id: int,
    request: AIProviderUpdate,
    db: Session = Depends(get_db)
):
    """Обновить AI провайдера"""
    service = AIProviderService(db)
    provider = service.update(provider_id, request)
    if not provider:
        raise HTTPException(status_code=404, detail="Провайдер не найден")
    return provider


@router.delete("/{provider_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_provider(provider_id: int, db: Session = Depends(get_db)):
    """Удалить AI провайдера"""
    service = AIProviderService(db)
    if not service.delete(provider_id):
        raise HTTPException(status_code=404, detail="Провайдер не найден")
