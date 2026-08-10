"""
API роутеры
"""
from .endpoints import (
    health_router,
    auth_router,
    onboarding_router,
    ai_providers_router,
    ai_models_router,
    task_assignments_router,
    video_ai_profiles_router,
    generate_router,
    video_items_router,
    prompt_templates_router,
    analytics_router,
    publications_router,
    settings_router,
)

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
