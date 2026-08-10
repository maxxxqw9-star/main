"""
Prompt Templates endpoints - CRUD, versions, rollback, test
"""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from app.core.database import get_db
from app.schemas.prompt_template import (
    PromptTemplateCreate, 
    PromptTemplateUpdate, 
    PromptTemplateResponse,
    PromptTemplateVersionResponse,
    PromptTemplateRollbackRequest,
    PromptTemplateTestRequest,
    PromptTemplateTestResponse,
)
from app.services.prompt_template_service import PromptTemplateService

router = APIRouter(prefix="/prompt-templates", tags=["Prompt Templates"])


@router.get("", response_model=List[PromptTemplateResponse])
async def list_templates(db: Session = Depends(get_db)):
    """Получить список всех шаблонов промтов"""
    service = PromptTemplateService(db)
    return service.get_all()


@router.post("", response_model=PromptTemplateResponse, status_code=status.HTTP_201_CREATED)
async def create_template(
    request: PromptTemplateCreate,
    db: Session = Depends(get_db)
):
    """Создать новый шаблон промта"""
    service = PromptTemplateService(db)
    return service.create(request)


@router.get("/{template_key}", response_model=PromptTemplateResponse)
async def get_template(template_key: str, db: Session = Depends(get_db)):
    """Получить шаблон промта по ключу"""
    service = PromptTemplateService(db)
    template = service.get_by_key(template_key)
    if not template:
        raise HTTPException(status_code=404, detail="Шаблон не найден")
    return template


@router.put("/{template_key}", response_model=PromptTemplateResponse)
async def update_template(
    template_key: str,
    request: PromptTemplateUpdate,
    db: Session = Depends(get_db)
):
    """Обновить шаблон промта (создаёт новую версию)"""
    service = PromptTemplateService(db)
    template = service.update(template_key, request)
    if not template:
        raise HTTPException(status_code=404, detail="Шаблон не найден")
    return template


@router.delete("/{template_key}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_template(template_key: str, db: Session = Depends(get_db)):
    """Удалить шаблон промта"""
    service = PromptTemplateService(db)
    if not service.delete(template_key):
        raise HTTPException(status_code=404, detail="Шаблон не найден")


@router.get("/{template_key}/versions", response_model=List[PromptTemplateVersionResponse])
async def get_template_versions(template_key: str, db: Session = Depends(get_db)):
    """Получить все версии шаблона"""
    service = PromptTemplateService(db)
    versions = service.get_versions(template_key)
    return versions


@router.post("/{template_key}/rollback", response_model=PromptTemplateResponse)
async def rollback_template(
    template_key: str,
    request: PromptTemplateRollbackRequest,
    db: Session = Depends(get_db)
):
    """Откатиться к предыдущей версии шаблона"""
    service = PromptTemplateService(db)
    template = service.rollback(template_key, request.version_id)
    if not template:
        raise HTTPException(status_code=404, detail="Шаблон или версия не найдены")
    return template


@router.post("/{template_key}/test", response_model=PromptTemplateTestResponse)
async def test_template(
    template_key: str,
    request: PromptTemplateTestRequest,
    db: Session = Depends(get_db)
):
    """Протестировать шаблон с переменными"""
    service = PromptTemplateService(db)
    result = service.test_template(template_key, request.variables)
    return result


@router.post("/{template_key}/duplicate", response_model=PromptTemplateResponse)
async def duplicate_template(
    template_key: str,
    new_key: str,
    db: Session = Depends(get_db)
):
    """Дублировать шаблон с новым ключом"""
    service = PromptTemplateService(db)
    template = service.duplicate(template_key, new_key)
    if not template:
        raise HTTPException(status_code=404, detail="Шаблон не найден")
    return template
