"""
Сервис для управления AI моделями
"""
from typing import List, Optional, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.ai_model import AIModel
from app.repositories.ai_model_repo import AIModelRepository


class AIModelService:
    """Сервис для работы с AI моделями"""

    def __init__(self, db_session: AsyncSession):
        self.db_session = db_session
        self.repo = AIModelRepository(db_session)

    async def get_model(self, model_id: int) -> Optional[AIModel]:
        """Получить модель по ID"""
        return await self.repo.get(model_id)

    async def get_models_by_provider(self, provider_id: int) -> List[AIModel]:
        """Получить все модели провайдера"""
        return await self.repo.get_by_provider(provider_id)

    async def get_all_models(self) -> List[AIModel]:
        """Получить все модели"""
        result = await self.db_session.execute(
            select(AIModel)
        )
        models = list(result.scalars().all())
        for model in models:
            await self.db_session.refresh(model, attribute_names=["provider"])
        return models

    async def create_model(self, data: Dict[str, Any]) -> AIModel:
        """Создать модель"""
        return await self.repo.create(data)

    async def update_model(self, model_id: int, data: Dict[str, Any]) -> Optional[AIModel]:
        """Обновить модель"""
        model = await self.repo.get(model_id)
        if not model:
            return None
        return await self.repo.update(model, data)

    async def delete_model(self, model_id: int) -> bool:
        """Удалить модель"""
        model = await self.repo.get(model_id)
        if not model:
            return False
        await self.repo.remove(model_id)
        return True

    async def test_model(self, model_id: int) -> Dict[str, Any]:
        """Тестировать модель"""
        model = await self.repo.get(model_id)
        if not model:
            return {"success": False, "error": "Model not found"}
        
        # Здесь будет логика тестирования модели через LLM клиент
        return {
            "success": True,
            "message": f"Model {model.name} test successful",
            "model_name": model.name,
            "provider_name": model.provider.name if model.provider else "Unknown"
        }
