"""
Репозиторий для логов LLM запросов
"""
from typing import Optional, List
from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.llm_request_log import LLMRequestLog
from app.repositories.base import BaseRepository


class LLMLogRepository(BaseRepository[LLMRequestLog]):
    """Репозиторий для LLMRequestLog"""

    def __init__(self, db_session: AsyncSession):
        super().__init__(LLMRequestLog, db_session)

    async def get_by_model(self, model_id: int, limit: int = 50) -> List[LLMRequestLog]:
        """Получить логи по модели"""
        result = await self.db_session.execute(
            select(LLMRequestLog)
            .where(LLMRequestLog.model_id == model_id)
            .order_by(desc(LLMRequestLog.created_at))
            .limit(limit)
        )
        return list(result.scalars().all())

    async def get_recent_logs(self, limit: int = 100) -> List[LLMRequestLog]:
        """Получить последние логи"""
        result = await self.db_session.execute(
            select(LLMRequestLog)
            .order_by(desc(LLMRequestLog.created_at))
            .limit(limit)
        )
        return list(result.scalars().all())

    async def create_log(self, log_data: dict) -> LLMRequestLog:
        """Создать запись лога"""
        log = LLMRequestLog(**log_data)
        self.db_session.add(log)
        await self.db_session.commit()
        await self.db_session.refresh(log)
        return log
