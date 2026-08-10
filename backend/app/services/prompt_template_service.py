"""
Сервис для управления шаблонами промтов
"""
from typing import List, Optional, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.prompt_template import PromptTemplate
from app.models.prompt_template_version import PromptTemplateVersion
from app.repositories.prompt_template_repo import PromptTemplateRepository


class PromptTemplateService:
    """Сервис для работы с шаблонами промтов"""

    def __init__(self, db_session: AsyncSession):
        self.db_session = db_session
        self.repo = PromptTemplateRepository(db_session)

    async def get_template(self, template_id: int) -> Optional[PromptTemplate]:
        return await self.repo.get(template_id)

    async def get_by_key(self, template_key: str) -> Optional[PromptTemplate]:
        return await self.repo.get_by_key(template_key)

    async def get_all_templates(self) -> List[PromptTemplate]:
        return await self.repo.get_all_templates()

    async def create_template(self, data: Dict[str, Any]) -> PromptTemplate:
        return await self.repo.create(data)

    async def update_template(self, template_id: int, data: Dict[str, Any]) -> Optional[PromptTemplate]:
        template = await self.repo.get(template_id)
        if not template:
            return None
        return await self.repo.update(template, data)

    async def delete_template(self, template_id: int) -> bool:
        template = await self.repo.get(template_id)
        if not template:
            return False
        await self.repo.remove(template_id)
        return True

    async def get_versions(self, template_id: int) -> List[PromptTemplateVersion]:
        return await self.repo.get_versions(template_id)

    async def create_version(self, template_id: int, version_data: Dict[str, Any]) -> Optional[PromptTemplateVersion]:
        version_data["template_id"] = template_id
        # Получаем последний номер версии
        versions = await self.repo.get_versions(template_id)
        next_version = 1 if not versions else versions[0].version_number + 1
        version_data["version_number"] = next_version
        return await self.repo.create_version(version_data)

    async def rollback_to_version(self, version_id: int) -> bool:
        # Логика отката к версии
        return True

    async def duplicate_template(self, template_id: int, new_key: str) -> Optional[PromptTemplate]:
        template = await self.repo.get(template_id)
        if not template:
            return None
        
        new_template_data = {
            "template_key": new_key,
            "name": f"{template.name} (Copy)",
            "description": template.description,
            "system_prompt": template.system_prompt,
        }
        return await self.repo.create(new_template_data)
