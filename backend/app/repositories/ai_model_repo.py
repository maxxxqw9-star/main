"""
Репозиторий для работы с AI моделями
"""
from typing import Optional, List
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.ai_model import AIModel
from app.repositories.base import BaseRepository


class AIModelRepository(BaseRepository[AIModel]):
    """Репозиторий для AIModel"""

    def __init__(self, db_session: AsyncSession):
        super().__init__(AIModel, db_session)

    async def get_by_provider(self, provider_id: int) -> List[AIModel]:
        """Получить все модели провайдера"""
        result = await self.db_session.execute(
            select(AIModel).where(AIModel.provider_id == provider_id)
        )
        return list(result.scalars().all())

    async def get_by_name(self, name: str) -> Optional[AIModel]:
        """Получить модель по имени"""
        result = await self.db_session.execute(
            select(AIModel).where(AIModel.name == name)
        )
        return result.scalar_one_or_none()

    async def get_active_models(self) -> List[AIModel]:
        """Получить все активные модели"""
        result = await self.db_session.execute(
            select(AIModel).where(AIModel.is_active == True)
        )
        return list(result.scalars().all())

    async def get_model_for_task(self, task_key: str) -> Optional[AIModel]:
        """Получить модель для задачи по ключу назначения"""
        from app.models.ai_task_assignment import AITaskAssignment
        result = await self.db_session.execute(
            select(AIModel)
            .join(AITaskAssignment, AITaskAssignment.model_id == AIModel.id)
            .where(AITaskAssignment.task_key == task_key)
            .where(AITaskAssignment.is_primary == True)
        )
        return result.scalar_one_or_none()
