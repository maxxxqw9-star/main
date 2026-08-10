"""
Репозитории для доступа к данным
"""
from .base import BaseRepository
from .ai_provider_repo import AIProviderRepository
from .ai_model_repo import AIModelRepository
from .task_assignment_repo import TaskAssignmentRepository
from .video_ai_profile_repo import VideoAIProfileRepository
from .prompt_template_repo import PromptTemplateRepository
from .video_item_repo import VideoItemRepository
from .analytics_repo import AnalyticsRepository
from .insight_repo import InsightRepository
from .publication_repo import PublicationRepository
from .llm_log_repo import LLMLogRepository

__all__ = [
    "BaseRepository",
    "AIProviderRepository",
    "AIModelRepository",
    "TaskAssignmentRepository",
    "VideoAIProfileRepository",
    "PromptTemplateRepository",
    "VideoItemRepository",
    "AnalyticsRepository",
    "InsightRepository",
    "PublicationRepository",
    "LLMLogRepository",
]
