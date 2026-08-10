"""
Репозиторий для аналитических метрик
"""
from typing import Optional, List
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.analytics_metric import AnalyticsMetric
from app.repositories.base import BaseRepository


class AnalyticsRepository(BaseRepository[AnalyticsMetric]):
    """Репозиторий для AnalyticsMetric"""

    def __init__(self, db_session: AsyncSession):
        super().__init__(AnalyticsMetric, db_session)

    async def get_by_video(self, video_id: int) -> List[AnalyticsMetric]:
        """Получить метрики по видео"""
        result = await self.db_session.execute(
            select(AnalyticsMetric).where(AnalyticsMetric.video_item_id == video_id)
        )
        return list(result.scalars().all())

    async def upsert_metric(self, video_id: int, date: str, platform: str, metric_name: str, value: float) -> AnalyticsMetric:
        """Обновить или создать метрику (upsert)"""
        existing = await self.db_session.execute(
            select(AnalyticsMetric).where(
                AnalyticsMetric.video_item_id == video_id,
                AnalyticsMetric.date == date,
                AnalyticsMetric.platform == platform,
                AnalyticsMetric.metric_name == metric_name
            )
        )
        metric = existing.scalar_one_or_none()
        
        if metric:
            metric.value = value
            await self.db_session.commit()
            await self.db_session.refresh(metric)
        else:
            metric_data = {
                "video_item_id": video_id,
                "date": date,
                "platform": platform,
                "metric_name": metric_name,
                "value": value
            }
            metric = AnalyticsMetric(**metric_data)
            self.db_session.add(metric)
            await self.db_session.commit()
            await self.db_session.refresh(metric)
        
        return metric

    async def get_metrics_summary(self, video_id: int) -> dict:
        """Получить сводку метрик по видео"""
        metrics = await self.get_by_video(video_id)
        summary = {}
        for metric in metrics:
            if metric.metric_name not in summary:
                summary[metric.metric_name] = 0
            summary[metric.metric_name] += metric.value
        return summary
