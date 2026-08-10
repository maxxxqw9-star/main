"""
Сервис инсайтов
"""
from typing import List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.insight_repo import InsightRepository


class InsightService:
    """Сервис для работы с инсайтами"""

    def __init__(self, db_session: AsyncSession):
        self.db_session = db_session
        self.repo = InsightRepository(db_session)

    async def generate_insights(self, video_id: int) -> List[Dict[str, Any]]:
        """Сгенерировать инсайты по видео (строгий JSON по разделу 12)"""
        # Здесь будет логика генерации через LLM
        return []

    async def get_insights(self, video_id: int) -> List[Dict[str, Any]]:
        """Получить инсайты по видео"""
        insights = await self.repo.get_by_video(video_id)
        return [{"id": i.id, "category": i.category, "content": i.content} for i in insights]
