"""
Репозиторий для назначений задач AI моделям
"""
from typing import Optional, List
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.ai_task_assignment import AITaskAssignment
from app.repositories.base import BaseRepository


class TaskAssignmentRepository(BaseRepository[AITaskAssignment]):
    """Репозиторий для AITaskAssignment"""

    def __init__(self, db_session: AsyncSession):
        super().__init__(AITaskAssignment, db_session)

    async def get_by_model(self, model_id: int) -> List[AITaskAssignment]:
        """Получить все назначения для модели"""
        result = await self.db_session.execute(
            select(AITaskAssignment).where(AITaskAssignment.model_id == model_id)
        )
        return list(result.scalars().all())

    async def get_by_task_key(self, task_key: str) -> List[AITaskAssignment]:
        """Получить все назначения для задачи"""
        result = await self.db_session.execute(
            select(AITaskAssignment).where(AITaskAssignment.task_key == task_key)
        )
        return list(result.scalars().all())

    async def get_primary_for_task(self, task_key: str) -> Optional[AITaskAssignment]:
        """Получить основное назначение для задачи"""
        result = await self.db_session.execute(
            select(AITaskAssignment)
            .where(AITaskAssignment.task_key == task_key)
            .where(AITaskAssignment.is_primary == True)
        )
        return result.scalar_one_or_none()

    async def get_all_assignments(self) -> List[AITaskAssignment]:
        """Получить все назначения с моделями и провайдерами"""
        result = await self.db_session.execute(select(AITaskAssignment))
        assignments = list(result.scalars().all())
        for assignment in assignments:
            await self.db_session.refresh(assignment, attribute_names=["model"])
            if assignment.model:
                await self.db_session.refresh(assignment.model, attribute_names=["provider"])
        return assignments
