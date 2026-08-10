"""
Репозиторий для инсайтов
"""
from typing import Optional, List
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.insight import Insight
from app.repositories.base import BaseRepository


class InsightRepository(BaseRepository[Insight]):
    """Репозиторий для Insight"""

    def __init__(self, db_session: AsyncSession):
        super().__init__(Insight, db_session)

    async def get_by_video(self, video_id: int) -> List[Insight]:
        """Получить инсайты по видео"""
        result = await self.db_session.execute(
            select(Insight).where(Insight.video_item_id == video_id)
        )
        return list(result.scalars().all())

    async def get_all_insights(self) -> List[Insight]:
        """Получить все инсайты с видео"""
        result = await self.db_session.execute(select(Insight))
        insights = list(result.scalars().all())
        for insight in insights:
            await self.db_session.refresh(insight, attribute_names=["video"])
        return insights

    async def create_insight(self, video_id: int, content: dict, category: str) -> Insight:
        """Создать инсайт"""
        insight_data = {
            "video_item_id": video_id,
            "content": content,
            "category": category
        }
        insight = Insight(**insight_data)
        self.db_session.add(insight)
        await self.db_session.commit()
        await self.db_session.refresh(insight)
        return insight
