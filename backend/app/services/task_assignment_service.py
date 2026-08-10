"""
Сервис для управления назначениями задач AI моделям
"""
from typing import List, Optional, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.ai_task_assignment import AITaskAssignment
from app.repositories.task_assignment_repo import TaskAssignmentRepository


class TaskAssignmentService:
    """Сервис для работы с назначениями задач"""

    def __init__(self, db_session: AsyncSession):
        self.db_session = db_session
        self.repo = TaskAssignmentRepository(db_session)

    async def get_assignments(self) -> List[AITaskAssignment]:
        """Получить все назначения"""
        return await self.repo.get_all_assignments()

    async def get_by_model(self, model_id: int) -> List[AITaskAssignment]:
        """Получить назначения для модели"""
        return await self.repo.get_by_model(model_id)

    async def get_by_task_key(self, task_key: str) -> List[AITaskAssignment]:
        """Получить назначения для задачи"""
        return await self.repo.get_by_task_key(task_key)

    async def upsert_assignment(self, data: Dict[str, Any]) -> AITaskAssignment:
        """Создать или обновить назначение"""
        # Проверяем существует ли назначение
        existing = await self.repo.get(data.get("id"))
        if existing:
            return await self.repo.update(existing, data)
        return await self.repo.create(data)

    async def delete_assignment(self, assignment_id: int) -> bool:
        """Удалить назначение"""
        assignment = await self.repo.get(assignment_id)
        if not assignment:
            return False
        await self.repo.remove(assignment_id)
        return True

    async def get_model_for_task(self, task_key: str) -> Optional[Dict[str, Any]]:
        """Получить модель для задачи с fallback логикой"""
        primary = await self.repo.get_primary_for_task(task_key)
        if primary and primary.model:
            return {
                "model": primary.model,
                "is_fallback": False
            }
        
        # Fallback: ищем любую активную модель для этой задачи
        assignments = await self.repo.get_by_task_key(task_key)
        for assignment in assignments:
            if assignment.model and assignment.model.is_active:
                return {
                    "model": assignment.model,
                    "is_fallback": True
                }
        
        return None
