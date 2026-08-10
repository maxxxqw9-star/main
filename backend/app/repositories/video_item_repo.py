"""
Репозиторий для видео элементов
"""
from typing import Optional, List
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.video_item import VideoItem
from app.repositories.base import BaseRepository


class VideoItemRepository(BaseRepository[VideoItem]):
    """Репозиторий для VideoItem"""

    def __init__(self, db_session: AsyncSession):
        super().__init__(VideoItem, db_session)

    async def get_all_videos(self) -> List[VideoItem]:
        """Получить все видео элементы"""
        result = await self.db_session.execute(select(VideoItem))
        return list(result.scalars().all())

    async def get_by_profile(self, profile_id: int) -> List[VideoItem]:
        """Получить видео по профилю"""
        result = await self.db_session.execute(
            select(VideoItem).where(VideoItem.video_ai_profile_id == profile_id)
        )
        return list(result.scalars().all())

    async def get_ready_for_publication(self) -> List[VideoItem]:
        """Получить видео готовые к публикации"""
        result = await self.db_session.execute(
            select(VideoItem).where(VideoItem.status == "ready")
        )
        return list(result.scalars().all())
