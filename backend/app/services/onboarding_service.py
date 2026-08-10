"""
Сервис онбординга
"""
from typing import Dict, Any
from sqlalchemy.ext.asyncio import AsyncSession

from app.repositories.ai_provider_repo import AIProviderRepository
from app.repositories.ai_model_repo import AIModelRepository


class OnboardingService:
    """Сервис для проверки статуса онбординга"""

    def __init__(self, db_session: AsyncSession):
        self.db_session = db_session
        self.provider_repo = AIProviderRepository(db_session)
        self.model_repo = AIModelRepository(db_session)

    async def get_onboarding_status(self) -> Dict[str, Any]:
        """Получить статус онбординга"""
        providers = await self.provider_repo.get_all_with_models()
        
        # Проверяем есть ли хотя бы один активный провайдер с моделями
        has_active_provider = any(p.is_active for p in providers)
        has_model = any(
            hasattr(p, 'models') and len(p.models) > 0 
            for p in providers if p.is_active
        )
        
        is_complete = has_active_provider and has_model
        
        return {
            "is_complete": is_complete,
            "has_providers": len(providers) > 0,
            "has_active_provider": has_active_provider,
            "has_model": has_model,
            "providers_count": len(providers),
        }
