"""
Сервис контекста промтов
"""
from typing import Dict, Any


class PromptContextService:
    """Сервис для подстановки контекста в промты"""

    async def build_context(self, video_id: int) -> Dict[str, Any]:
        """Построить контекст для промта"""
        # {{analytics_summary}}, {{top_hooks}} и т.д.
        return {
            "analytics_summary": "",
            "top_hooks": [],
        }
