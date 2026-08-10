"""
Сервис публикаций
"""
from typing import List, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.publication_repo import PublicationRepository


class PublicationService:
    """Сервис для работы с публикациями"""

    def __init__(self, db_session: AsyncSession):
        self.db_session = db_session
        self.repo = PublicationRepository(db_session)

    async def prepare_publication(self, video_id: int) -> Dict[str, Any]:
        """Подготовить публикацию"""
        return {"ready": True}

    async def confirm_publication(self, publication_id: int) -> bool:
        """Подтвердить публикацию"""
        pub = await self.repo.confirm_publication(publication_id)
        return pub is not None

    async def get_publications(self) -> List[Dict[str, Any]]:
        """Получить все публикации"""
        pubs = await self.repo.get_all_publications()
        return [{"id": p.id, "status": p.status} for p in pubs]
