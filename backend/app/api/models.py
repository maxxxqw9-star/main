"""
API для управления AI моделями
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from ..core.database import get_db
from ..models.ai_model import AIModel
from pydantic import BaseModel

router = APIRouter()


class ModelCreate(BaseModel):
    provider_id: int
    name: str
    model_name: str
    context_length: int = 8192
    max_tokens: int = 4096
    temperature_default: float = 0.7
    supports_json: bool = False
    supports_tools: bool = False
    supports_system_messages: bool = True
    is_active: bool = True
    notes: Optional[str] = None


class ModelUpdate(BaseModel):
    name: Optional[str] = None
    model_name: Optional[str] = None
    context_length: Optional[int] = None
    max_tokens: Optional[int] = None
    temperature_default: Optional[float] = None
    supports_json: Optional[bool] = None
    supports_tools: Optional[bool] = None
    supports_system_messages: Optional[bool] = None
    is_active: Optional[bool] = None
    notes: Optional[str] = None


class ModelResponse(BaseModel):
    id: int
    provider_id: int
    name: str
    model_name: str
    context_length: int
    max_tokens: int
    temperature_default: float
    supports_json: bool
    supports_tools: bool
    supports_system_messages: bool
    is_active: bool
    notes: Optional[str] = None
    
    class Config:
        from_attributes = True


@router.get("", response_model=List[ModelResponse])
async def list_models(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Получить список всех моделей"""
    models = db.query(AIModel).offset(skip).limit(limit).all()
    return models


@router.get("/{model_id}", response_model=ModelResponse)
async def get_model(model_id: int, db: Session = Depends(get_db)):
    """Получить модель по ID"""
    model = db.query(AIModel).filter(AIModel.id == model_id).first()
    if not model:
        raise HTTPException(status_code=404, detail="Модель не найдена")
    return model


@router.post("", response_model=ModelResponse, status_code=status.HTTP_201_CREATED)
async def create_model(model: ModelCreate, db: Session = Depends(get_db)):
    """Создать новую модель"""
    db_model = AIModel(
        provider_id=model.provider_id,
        name=model.name,
        model_name=model.model_name,
        context_length=model.context_length,
        max_tokens=model.max_tokens,
        temperature_default=model.temperature_default,
        supports_json=model.supports_json,
        supports_tools=model.supports_tools,
        supports_system_messages=model.supports_system_messages,
        is_active=model.is_active,
        notes=model.notes,
    )
    db.add(db_model)
    db.commit()
    db.refresh(db_model)
    return db_model


@router.put("/{model_id}", response_model=ModelResponse)
async def update_model(model_id: int, model_update: ModelUpdate, db: Session = Depends(get_db)):
    """Обновить модель"""
    db_model = db.query(AIModel).filter(AIModel.id == model_id).first()
    if not db_model:
        raise HTTPException(status_code=404, detail="Модель не найдена")
    
    update_data = model_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_model, field, value)
    
    db.commit()
    db.refresh(db_model)
    return db_model


@router.delete("/{model_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_model(model_id: int, db: Session = Depends(get_db)):
    """Удалить модель"""
    db_model = db.query(AIModel).filter(AIModel.id == model_id).first()
    if not db_model:
        raise HTTPException(status_code=404, detail="Модель не найдена")
    
    db.delete(db_model)
    db.commit()
    return None
