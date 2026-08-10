"""
Authentication endpoints - login, logout
"""

from fastapi import APIRouter, Depends, Response
from pydantic import BaseModel

from app.core.security import verify_password, create_access_token
from app.core.config import settings

router = APIRouter(prefix="/auth", tags=["Authentication"])


class LoginRequest(BaseModel):
    password: str


@router.post("/login")
async def login(request: LoginRequest, response: Response):
    """
    Аутентификация пользователя по паролю.
    Устанавливает JWT токен в HTTP-only cookie.
    """
    if not verify_password(request.password, settings.ADMIN_PASSWORD_HASH):
        from app.core.exceptions import AuthenticationError
        raise AuthenticationError("Неверный пароль")
    
    token = create_access_token(data={"sub": "admin"})
    
    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True,
        secure=settings.FRONTEND_URL.startswith("https"),
        samesite="lax",
        max_age=60 * 60 * 24,  # 1 день
    )
    
    return {"message": "Успешный вход"}


@router.post("/logout")
async def logout(response: Response):
    """
    Выход пользователя.
    Удаляет JWT токен из cookie.
    """
    response.delete_cookie(key="access_token")
    return {"message": "Успешный выход"}
