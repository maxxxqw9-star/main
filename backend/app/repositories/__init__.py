"""
Репозитории для доступа к БД
"""
from .base import BaseRepository
from .provider_repository import ProviderRepository

__all__ = [
    "BaseRepository",
    "ProviderRepository",
]
