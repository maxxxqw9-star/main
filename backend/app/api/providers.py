"""
API для управления AI провайдерами
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Optional
from ..core.database import get_db
from ..models.ai_provider import AIProvider, ProviderType, APIKeySource
from ..core.encryption import encryption_service
from pydantic import BaseModel, Field

router = APIRouter()


class ProviderCreate(BaseModel):
    name: str
    type: ProviderType
    base_url: str
    api_key_source: APIKeySource = APIKeySource.DATABASE
    api_key_env: Optional[str] = None
    encrypted_api_key: Optional[str] = None
    timeout: int = 30
    is_active: bool = True
    notes: Optional[str] = None


class ProviderUpdate(BaseModel):
    name: Optional[str] = None
    base_url: Optional[str] = None
    api_key_source: Optional[APIKeySource] = None
    api_key_env: Optional[str] = None
    encrypted_api_key: Optional[str] = None
    timeout: Optional[int] = None
    is_active: Optional[bool] = None
    notes: Optional[str] = None


class ProviderResponse(BaseModel):
    id: int
    name: str
    type: ProviderType
    base_url: str
    api_key_source: APIKeySource
    api_key_env: Optional[str] = None
    timeout: int
    is_active: bool
    notes: Optional[str] = None
    
    class Config:
        from_attributes = True


@router.get("", response_model=List[ProviderResponse])
async def list_providers(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    """Получить список всех провайдеров"""
    providers = db.query(AIProvider).offset(skip).limit(limit).all()
    return providers


@router.get("/{provider_id}", response_model=ProviderResponse)
async def get_provider(provider_id: int, db: Session = Depends(get_db)):
    """Получить провайдера по ID"""
    provider = db.query(AIProvider).filter(AIProvider.id == provider_id).first()
    if not provider:
        raise HTTPException(status_code=404, detail="Провайдер не найден")
    return provider


@router.post("", response_model=ProviderResponse, status_code=status.HTTP_201_CREATED)
async def create_provider(provider: ProviderCreate, db: Session = Depends(get_db)):
    """Создать нового провайдера"""
    # Шифрование API ключа если он предоставлен
    encrypted_key = None
    if provider.encrypted_api_key and provider.api_key_source == APIKeySource.DATABASE:
        encrypted_key = encryption_service.encrypt(provider.encrypted_api_key)
    
    db_provider = AIProvider(
        name=provider.name,
        type=provider.type,
        base_url=provider.base_url,
        api_key_source=provider.api_key_source,
        api_key_env=provider.api_key_env,
        encrypted_api_key=encrypted_key,
        timeout=provider.timeout,
        is_active=provider.is_active,
        notes=provider.notes,
    )
    db.add(db_provider)
    db.commit()
    db.refresh(db_provider)
    return db_provider


@router.put("/{provider_id}", response_model=ProviderResponse)
async def update_provider(provider_id: int, provider_update: ProviderUpdate, db: Session = Depends(get_db)):
    """Обновить провайдера"""
    db_provider = db.query(AIProvider).filter(AIProvider.id == provider_id).first()
    if not db_provider:
        raise HTTPException(status_code=404, detail="Провайдер не найден")
    
    update_data = provider_update.model_dump(exclude_unset=True)
    
    # Шифрование API ключа если он обновляется
    if "encrypted_api_key" in update_data and update_data["encrypted_api_key"]:
        update_data["encrypted_api_key"] = encryption_service.encrypt(update_data["encrypted_api_key"])
    
    for field, value in update_data.items():
        setattr(db_provider, field, value)
    
    db.commit()
    db.refresh(db_provider)
    return db_provider


@router.delete("/{provider_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_provider(provider_id: int, db: Session = Depends(get_db)):
    """Удалить провайдера"""
    db_provider = db.query(AIProvider).filter(AIProvider.id == provider_id).first()
    if not db_provider:
        raise HTTPException(status_code=404, detail="Провайдер не найден")
    
    db.delete(db_provider)
    db.commit()
    return None
