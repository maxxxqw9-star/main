"""
Сервис для управления видео AI профилями
"""
from typing import List, Optional, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.video_ai_profile import VideoAIProfile
from app.repositories.video_ai_profile_repo import VideoAIProfileRepository


class VideoAIProfileService:
    """Сервис для работы с видео AI профилями"""

    def __init__(self, db_session: AsyncSession):
        self.db_session = db_session
        self.repo = VideoAIProfileRepository(db_session)

    async def get_profile(self, profile_id: int) -> Optional[VideoAIProfile]:
        """Получить профиль по ID"""
        return await self.repo.get(profile_id)

    async def get_all_profiles(self) -> List[VideoAIProfile]:
        """Получить все профили"""
        return await self.repo.get_all_profiles()

    async def create_profile(self, data: Dict[str, Any]) -> VideoAIProfile:
        """Создать профиль"""
        return await self.repo.create(data)

    async def update_profile(self, profile_id: int, data: Dict[str, Any]) -> Optional[VideoAIProfile]:
        """Обновить профиль"""
        profile = await self.repo.get(profile_id)
        if not profile:
            return None
        return await self.repo.update(profile, data)

    async def delete_profile(self, profile_id: int) -> bool:
        """Удалить профиль"""
        profile = await self.repo.get(profile_id)
        if not profile:
            return False
        await self.repo.remove(profile_id)
        return True

    @staticmethod
    def calculate_duration_intersection(profile_data: Dict[str, Any]) -> Dict[str, Any]:
        """Рассчитать пересечение длительностей с предупреждениями"""
        warnings = []
        
        min_duration = profile_data.get("min_duration_seconds", 0)
        max_duration = profile_data.get("max_duration_seconds", 0)
        
        if min_duration > max_duration:
            warnings.append("Min duration exceeds max duration")
        
        if min_duration < 5:
            warnings.append("Min duration is very short (< 5s)")
        
        if max_duration > 3600:
            warnings.append("Max duration is very long (> 1h)")
        
        return {
            "min_duration": min_duration,
            "max_duration": max_duration,
            "intersection_valid": min_duration <= max_duration,
            "warnings": warnings
        }
