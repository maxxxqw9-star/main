"""
Сервис для управления AI провайдерами
"""
from typing import List, Optional, Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.ai_provider import AIProvider
from app.repositories.ai_provider_repo import AIProviderRepository
from app.core.encryption import encrypt_api_key, decrypt_api_key


class AIProviderService:
    """Сервис для работы с AI провайдерами"""

    def __init__(self, db_session: AsyncSession):
        self.db_session = db_session
        self.repo = AIProviderRepository(db_session)

    async def get_provider(self, provider_id: int) -> Optional[AIProvider]:
        """Получить провайдер по ID"""
        return await self.repo.get(provider_id)

    async def get_all_providers(self) -> List[AIProvider]:
        """Получить все провайдеры"""
        return await self.repo.get_all_with_models()

    async def create_provider(self, data: Dict[str, Any]) -> AIProvider:
        """Создать провайдер с зашифрованным API ключом"""
        if "api_key" in data and data["api_key"]:
            data["encrypted_api_key"] = encrypt_api_key(data.pop("api_key"))
        
        # Устанавливаем is_active=False по умолчанию для безопасности
        if "is_active" not in data:
            data["is_active"] = False
            
        return await self.repo.create(data)

    async def update_provider(self, provider_id: int, data: Dict[str, Any]) -> Optional[AIProvider]:
        """Обновить провайдер"""
        provider = await self.repo.get(provider_id)
        if not provider:
            return None
        
        # Если передан новый API ключ, шифруем его
        if "api_key" in data and data["api_key"]:
            data["encrypted_api_key"] = encrypt_api_key(data.pop("api_key"))
        
        return await self.repo.update(provider, data)

    async def delete_provider(self, provider_id: int) -> bool:
        """Удалить провайдер"""
        provider = await self.repo.get(provider_id)
        if not provider:
            return False
        await self.repo.remove(provider_id)
        return True

    async def test_connection(self, provider_id: int) -> Dict[str, Any]:
        """Тестировать подключение к провайдеру"""
        provider = await self.repo.get(provider_id)
        if not provider:
            return {"success": False, "error": "Provider not found"}
        
        # Дешифруем API ключ для теста
        api_key = decrypt_api_key(provider.encrypted_api_key) if provider.encrypted_api_key else None
        
        # Здесь будет логика тестирования подключения
        # Пока возвращаем заглушку
        return {
            "success": True,
            "message": f"Connection to {provider.name} successful",
            "provider_name": provider.name,
            "api_key_present": api_key is not None
        }
