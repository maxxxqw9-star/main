"""
Сервис аналитики
"""
from typing import List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.analytics_repo import AnalyticsRepository


class AnalyticsService:
    """Сервис для работы с аналитикой"""

    def __init__(self, db_session: AsyncSession):
        self.db_session = db_session
        self.repo = AnalyticsRepository(db_session)

    async def import_csv(self, video_id: int, csv_data: str) -> Dict[str, Any]:
        """Импортировать CSV с метриками"""
        # Парсинг CSV и ручной маппинг
        return {"imported": 0, "errors": []}

    async def get_metrics(self, video_id: int) -> List[Dict[str, Any]]:
        """Получить метрики по видео"""
        metrics = await self.repo.get_by_video(video_id)
        return [{"id": m.id, "name": m.metric_name, "value": m.value} for m in metrics]

    async def get_summary(self, video_id: int) -> Dict[str, Any]:
        """Получить сводку метрик"""
        return await self.repo.get_metrics_summary(video_id)
