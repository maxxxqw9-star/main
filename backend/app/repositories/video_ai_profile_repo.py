"""
Репозиторий для видео AI профилей
"""
from typing import Optional, List
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.video_ai_profile import VideoAIProfile
from app.repositories.base import BaseRepository


class VideoAIProfileRepository(BaseRepository[VideoAIProfile]):
    """Репозиторий для VideoAIProfile"""

    def __init__(self, db_session: AsyncSession):
        super().__init__(VideoAIProfile, db_session)

    async def get_by_name(self, name: str) -> Optional[VideoAIProfile]:
        """Получить профиль по имени"""
        result = await self.db_session.execute(
            select(VideoAIProfile).where(VideoAIProfile.name == name)
        )
        return result.scalar_one_or_none()

    async def get_all_profiles(self) -> List[VideoAIProfile]:
        """Получить все профили"""
        result = await self.db_session.execute(select(VideoAIProfile))
        return list(result.scalars().all())
