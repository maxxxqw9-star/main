"""
Сервис для работы с AI моделями и генерации ответов
"""
from sqlalchemy.orm import Session
from typing import List, Optional, Dict, Any
from ..repositories.provider_repository import ProviderRepository
from ..models.ai_provider import AIProvider
from ..models.ai_model import AIModel
from ..integrations.llm_client import LLMClient


class AIService:
    """Сервис для работы с AI моделями"""
    
    def __init__(self, db: Session):
        self.db = db
        self.provider_repo = ProviderRepository(db)
    
    def get_model(self, model_id: int) -> Optional[AIModel]:
        """Получить модель по ID"""
        return self.db.query(AIModel).filter(AIModel.id == model_id).first()
    
    def get_active_models(self) -> List[AIModel]:
        """Получить список активных моделей"""
        return self.db.query(AIModel).filter(AIModel.is_active == True).all()
    
    def get_models_by_provider(self, provider_id: int) -> List[AIModel]:
        """Получить модели конкретного провайдера"""
        return self.db.query(AIModel).filter(
            AIModel.provider_id == provider_id,
            AIModel.is_active == True
        ).all()
    
    async def generate_response(
        self,
        model_id: int,
        messages: list[Dict[str, str]],
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        stream: bool = False,
        json_response: bool = False,
    ) -> Dict[str, Any]:
        """
        Сгенерировать ответ с помощью AI модели
        
        Args:
            model_id: ID модели
            messages: Сообщения для отправки
            temperature: Температура генерации
            max_tokens: Максимум токенов
            stream: Потоковый режим
            json_response: Требовать JSON ответ
        
        Returns:
            Ответ от модели
        """
        model = self.get_model(model_id)
        if not model:
            raise ValueError(f"Модель с ID {model_id} не найдена")
        
        provider = model.provider
        if not provider or not provider.is_active:
            raise ValueError(f"Провайдер модели {model_id} не активен")
        
        # Получаем API ключ через сервис провайдера
        from ..services.provider_service import ProviderService
        provider_service = ProviderService(self.db)
        api_key = provider_service.get_api_key(provider)
        
        if not api_key and provider.api_key_source.value == "database":
            raise ValueError("API ключ не настроен для этого провайдера")
        
        # Создаем клиент и отправляем запрос
        client = LLMClient(provider, model, api_key or "")
        response = await client.chat_completion(
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens,
            stream=stream,
            json_response=json_response,
        )
        
        # Логируем запрос (опционально)
        self._log_request(model_id, messages, response)
        
        return response
    
    def _log_request(self, model_id: int, messages: list, response: dict):
        """Логирование запросов к AI (для будущего использования)"""
        # TODO: Реализовать логирование в таблицу llm_request_logs
        pass
    
    async def test_model_connection(self, model_id: int) -> bool:
        """Проверить подключение к модели"""
        model = self.get_model(model_id)
        if not model:
            return False
        
        provider = model.provider
        if not provider:
            return False
        
        from ..services.provider_service import ProviderService
        provider_service = ProviderService(self.db)
        api_key = provider_service.get_api_key(provider)
        
        client = LLMClient(provider, model, api_key or "")
        return await client.test_connection()
