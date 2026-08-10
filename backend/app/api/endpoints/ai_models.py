"""
AI Models endpoints - CRUD operations and testing
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.models.ai_model import AIModel
from app.schemas.ai_model import AIModelCreate, AIModelUpdate, AIModelResponse
from app.services.ai_model_service import AIModelService

router = APIRouter(prefix="/ai/models", tags=["AI Models"])


@router.get("", response_model=List[AIModelResponse])
async def list_models(db: Session = Depends(get_db)):
    """Получить список всех AI моделей"""
    service = AIModelService(db)
    return service.get_all()


@router.post("", response_model=AIModelResponse, status_code=status.HTTP_201_CREATED)
async def create_model(
    request: AIModelCreate,
    db: Session = Depends(get_db)
):
    """Создать новую AI модель"""
    service = AIModelService(db)
    return service.create(request)


@router.get("/{model_id}", response_model=AIModelResponse)
async def get_model(model_id: int, db: Session = Depends(get_db)):
    """Получить AI модель по ID"""
    service = AIModelService(db)
    model = service.get_by_id(model_id)
    if not model:
        raise HTTPException(status_code=404, detail="Модель не найдена")
    return model


@router.put("/{model_id}", response_model=AIModelResponse)
async def update_model(
    model_id: int,
    request: AIModelUpdate,
    db: Session = Depends(get_db)
):
    """Обновить AI модель"""
    service = AIModelService(db)
    model = service.update(model_id, request)
    if not model:
        raise HTTPException(status_code=404, detail="Модель не найдена")
    return model


@router.delete("/{model_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_model(model_id: int, db: Session = Depends(get_db)):
    """Удалить AI модель"""
    service = AIModelService(db)
    if not service.delete(model_id):
        raise HTTPException(status_code=404, detail="Модель не найдена")


@router.post("/{model_id}/test")
async def test_model(model_id: int, db: Session = Depends(get_db)):
    """Тестировать подключение к модели"""
    service = AIModelService(db)
    result = service.test_connection(model_id)
    if not result["success"]:
        raise HTTPException(status_code=400, detail=result["message"])
    return result
