"""
Репозиторий для работы с AI провайдерами
"""
from typing import Optional, List
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.ai_provider import AIProvider
from app.repositories.base import BaseRepository


class AIProviderRepository(BaseRepository[AIProvider]):
    """Репозиторий для AIProvider"""

    def __init__(self, db_session: AsyncSession):
        super().__init__(AIProvider, db_session)

    async def get_by_name(self, name: str) -> Optional[AIProvider]:
        """Получить провайдер по имени"""
        result = await self.db_session.execute(
            select(AIProvider).where(AIProvider.name == name)
        )
        return result.scalar_one_or_none()

    async def get_active_providers(self) -> List[AIProvider]:
        """Получить все активные провайдеры"""
        result = await self.db_session.execute(
            select(AIProvider).where(AIProvider.is_active == True)
        )
        return list(result.scalars().all())

    async def get_all_with_models(self) -> List[AIProvider]:
        """Получить все провайдеры с загруженными моделями"""
        result = await self.db_session.execute(
            select(AIProvider)
        )
        providers = list(result.scalars().all())
        # Загружаем модели для каждого провайдера
        for provider in providers:
            await self.db_session.refresh(provider, attribute_names=["models"])
        return providers
