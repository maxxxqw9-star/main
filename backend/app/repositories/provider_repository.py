"""
Репозиторий для работы с AI провайдерами
"""
from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.ai_provider import AIProvider, ProviderType
from .base import BaseRepository


class ProviderRepository(BaseRepository[AIProvider]):
    """Репозиторий для AI провайдеров"""
    
    def __init__(self, db: Session):
        super().__init__(AIProvider, db)
    
    def get_active_providers(self) -> List[AIProvider]:
        """Получить список активных провайдеров"""
        return self.db.query(AIProvider).filter(AIProvider.is_active == True).all()
    
    def get_by_type(self, provider_type: ProviderType) -> List[AIProvider]:
        """Получить провайдеры по типу"""
        return self.db.query(AIProvider).filter(AIProvider.type == provider_type).all()
    
    def get_by_name(self, name: str) -> Optional[AIProvider]:
        """Получить провайдера по имени"""
        return self.db.query(AIProvider).filter(AIProvider.name == name).first()
