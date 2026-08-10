"""
API endpoints module
"""

from .health import router as health_router
from .auth import router as auth_router
from .onboarding import router as onboarding_router
from .ai_providers import router as ai_providers_router
from .ai_models import router as ai_models_router
from .task_assignments import router as task_assignments_router
from .video_ai_profiles import router as video_ai_profiles_router
from .generate import router as generate_router
from .video_items import router as video_items_router
from .prompt_templates import router as prompt_templates_router
from .analytics import router as analytics_router
from .publications import router as publications_router
from .settings import router as settings_router

__all__ = [
    "health_router",
    "auth_router",
    "onboarding_router",
    "ai_providers_router",
    "ai_models_router",
    "task_assignments_router",
    "video_ai_profiles_router",
    "generate_router",
    "video_items_router",
    "prompt_templates_router",
    "analytics_router",
    "publications_router",
    "settings_router",
]
