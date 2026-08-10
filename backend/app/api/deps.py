"""
Dependency for authentication
"""

from fastapi import Depends, HTTPException, status, Cookie
from jose import JWTError, jwt

from app.core.config import settings
from app.core.security import ALGORITHM


async def get_current_user(access_token: str = Cookie(None)):
    """
    Получает текущего пользователя из JWT токена.
    
    Raises:
        HTTPException: Если токен невалиден или отсутствует
    """
    if not access_token:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Токен аутентификации отсутствует",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    try:
        payload = jwt.decode(
            access_token, 
            settings.APP_SECRET, 
            algorithms=[ALGORITHM]
        )
        sub: str = payload.get("sub")
        if sub is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Невалидный токен",
                headers={"WWW-Authenticate": "Bearer"},
            )
        return {"username": sub}
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Невалидный токен",
            headers={"WWW-Authenticate": "Bearer"},
        )
