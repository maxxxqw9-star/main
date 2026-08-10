"""
Сервис для управления AI провайдерами
"""
from sqlalchemy.orm import Session
from typing import List, Optional
from ..repositories.provider_repository import ProviderRepository
from ..models.ai_provider import AIProvider, ProviderType, APIKeySource
from ..core.encryption import encryption_service


class ProviderService:
    """Сервис для работы с AI провайдерами"""
    
    def __init__(self, db: Session):
        self.db = db
        self.repository = ProviderRepository(db)
    
    def get_provider(self, provider_id: int) -> Optional[AIProvider]:
        """Получить провайдера по ID"""
        return self.repository.get(provider_id)
    
    def get_all_providers(self, skip: int = 0, limit: int = 100) -> List[AIProvider]:
        """Получить список всех провайдеров"""
        return self.repository.get_all(skip=skip, limit=limit)
    
    def get_active_providers(self) -> List[AIProvider]:
        """Получить список активных провайдеров"""
        return self.repository.get_active_providers()
    
    def create_provider(
        self,
        name: str,
        provider_type: ProviderType,
        base_url: str,
        api_key: Optional[str] = None,
        api_key_source: APIKeySource = APIKeySource.DATABASE,
        api_key_env: Optional[str] = None,
        timeout: int = 30,
        is_active: bool = True,
        notes: Optional[str] = None
    ) -> AIProvider:
        """Создать нового провайдера"""
        encrypted_key = None
        if api_key and api_key_source == APIKeySource.DATABASE:
            encrypted_key = encryption_service.encrypt(api_key)
        
        return self.repository.create({
            "name": name,
            "type": provider_type,
            "base_url": base_url,
            "api_key_source": api_key_source,
            "api_key_env": api_key_env,
            "encrypted_api_key": encrypted_key,
            "timeout": timeout,
            "is_active": is_active,
            "notes": notes,
        })
    
    def update_provider(
        self,
        provider_id: int,
        **kwargs
    ) -> Optional[AIProvider]:
        """Обновить провайдера"""
        # Шифрование API ключа если он предоставлен
        if "api_key" in kwargs and kwargs["api_key"]:
            kwargs["encrypted_api_key"] = encryption_service.encrypt(kwargs.pop("api_key"))
        
        return self.repository.update(provider_id, kwargs)
    
    def delete_provider(self, provider_id: int) -> bool:
        """Удалить провайдера"""
        return self.repository.delete(provider_id)
    
    def get_api_key(self, provider: AIProvider) -> Optional[str]:
        """Получить API ключ провайдера (расшифрованный)"""
        if provider.api_key_source == APIKeySource.ENV:
            import os
            return os.getenv(provider.api_key_env)
        elif provider.encrypted_api_key:
            return encryption_service.decrypt(provider.encrypted_api_key)
        return None
