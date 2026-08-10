"""
Task Assignments endpoints - get/update task assignments for models
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import Dict

from app.core.database import get_db
from app.schemas.task_assignment import TaskAssignmentResponse, TaskAssignmentUpdate
from app.services.task_assignment_service import TaskAssignmentService

router = APIRouter(prefix="/ai/task-assignments", tags=["Task Assignments"])


@router.get("", response_model=Dict[str, TaskAssignmentResponse])
async def get_task_assignments(db: Session = Depends(get_db)):
    """
    Получить текущие назначения задач для AI моделей.
    Возвращает словарь: {task_key: model_info}
    """
    service = TaskAssignmentService(db)
    return service.get_all_assignments()


@router.put("", response_model=Dict[str, TaskAssignmentResponse])
async def update_task_assignments(
    request: TaskAssignmentUpdate,
    db: Session = Depends(get_db)
):
    """
    Обновить назначения задач для AI моделей.
    """
    service = TaskAssignmentService(db)
    return service.update_assignments(request)
