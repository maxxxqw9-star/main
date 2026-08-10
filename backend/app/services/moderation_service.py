"""
Сервис модерации контента
"""
from typing import Dict, Any


class ModerationService:
    """Сервис для модерации контента"""

    async def moderate_content(self, content: str) -> Dict[str, Any]:
        """Проверить контент на нарушения (без модели → low risk)"""
        # Заглушка - всегда возвращает low risk
        return {
            "risk_level": "low",
            "is_safe": True,
            "categories": {}
        }
