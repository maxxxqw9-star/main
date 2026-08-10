"""
Health check endpoint
"""

from fastapi import APIRouter

router = APIRouter(prefix="/health", tags=["Health"])


@router.get("")
@router.get("/")
async def health_check():
    """Проверка здоровья приложения"""
    return {"status": "healthy"}
