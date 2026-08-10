"""
Репозиторий для шаблонов промтов
"""
from typing import Optional, List
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.prompt_template import PromptTemplate
from app.models.prompt_template_version import PromptTemplateVersion
from app.repositories.base import BaseRepository


class PromptTemplateRepository(BaseRepository[PromptTemplate]):
    """Репозиторий для PromptTemplate"""

    def __init__(self, db_session: AsyncSession):
        super().__init__(PromptTemplate, db_session)

    async def get_by_key(self, template_key: str) -> Optional[PromptTemplate]:
        """Получить шаблон по ключу"""
        result = await self.db_session.execute(
            select(PromptTemplate).where(PromptTemplate.template_key == template_key)
        )
        return result.scalar_one_or_none()

    async def get_all_templates(self) -> List[PromptTemplate]:
        """Получить все шаблоны с последними версиями"""
        result = await self.db_session.execute(select(PromptTemplate))
        templates = list(result.scalars().all())
        for template in templates:
            await self.db_session.refresh(template, attribute_names=["versions"])
        return templates

    async def get_versions(self, template_id: int) -> List[PromptTemplateVersion]:
        """Получить все версии шаблона"""
        result = await self.db_session.execute(
            select(PromptTemplateVersion)
            .where(PromptTemplateVersion.template_id == template_id)
            .order_by(PromptTemplateVersion.version_number.desc())
        )
        return list(result.scalars().all())

    async def get_latest_version(self, template_id: int) -> Optional[PromptTemplateVersion]:
        """Получить последнюю версию шаблона"""
        result = await self.db_session.execute(
            select(PromptTemplateVersion)
            .where(PromptTemplateVersion.template_id == template_id)
            .order_by(PromptTemplateVersion.version_number.desc())
            .limit(1)
        )
        return result.scalar_one_or_none()

    async def create_version(self, version_data: dict) -> PromptTemplateVersion:
        """Создать новую версию шаблона"""
        version = PromptTemplateVersion(**version_data)
        self.db_session.add(version)
        await self.db_session.commit()
        await self.db_session.refresh(version)
        return version
