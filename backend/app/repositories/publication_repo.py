"""
Репозиторий для публикаций
"""
from typing import Optional, List
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.publication import Publication
from app.repositories.base import BaseRepository


class PublicationRepository(BaseRepository[Publication]):
    """Репозиторий для Publication"""

    def __init__(self, db_session: AsyncSession):
        super().__init__(Publication, db_session)

    async def get_by_video(self, video_id: int) -> List[Publication]:
        """Получить публикации по видео"""
        result = await self.db_session.execute(
            select(Publication).where(Publication.video_item_id == video_id)
        )
        return list(result.scalars().all())

    async def get_pending_publications(self) -> List[Publication]:
        """Получить ожидающие публикации"""
        result = await self.db_session.execute(
            select(Publication).where(Publication.status == "pending")
        )
        return list(result.scalars().all())

    async def get_all_publications(self) -> List[Publication]:
        """Получить все публикации с видео"""
        result = await self.db_session.execute(select(Publication))
        publications = list(result.scalars().all())
        for pub in publications:
            await self.db_session.refresh(pub, attribute_names=["video"])
        return publications

    async def confirm_publication(self, publication_id: int) -> Publication:
        """Подтвердить публикацию"""
        publication = await self.get(publication_id)
        if publication:
            publication.status = "confirmed"
            await self.db_session.commit()
            await self.db_session.refresh(publication)
        return publication
