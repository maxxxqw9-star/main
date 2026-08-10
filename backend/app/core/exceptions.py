"""
Пользовательские исключения
Формат: {"detail": "...", "error_code": "..."}
"""
from fastapi import HTTPException, status


class AppException(HTTPException):
    """Базовое исключение приложения"""
    
    def __init__(
        self,
        detail: str,
        error_code: str = "APP_ERROR",
        status_code: int = status.HTTP_400_BAD_REQUEST,
    ):
        super().__init__(
            status_code=status_code,
            detail=detail,
        )
        self.error_code = error_code


class NotFoundException(AppException):
    """Ресурс не найден"""
    
    def __init__(self, detail: str = "Ресурс не найден"):
        super().__init__(
            detail=detail,
            error_code="NOT_FOUND",
            status_code=status.HTTP_404_NOT_FOUND,
        )


class ValidationException(AppException):
    """Ошибка валидации"""
    
    def __init__(self, detail: str):
        super().__init__(
            detail=detail,
            error_code="VALIDATION_ERROR",
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
        )


class ConflictException(AppException):
    """Конфликт (например, дубликат)"""
    
    def __init__(self, detail: str):
        super().__init__(
            detail=detail,
            error_code="CONFLICT",
            status_code=status.HTTP_409_CONFLICT,
        )


class UnauthorizedException(AppException):
    """Неавторизованный доступ"""
    
    def __init__(self, detail: str = "Необходима авторизация"):
        super().__init__(
            detail=detail,
            error_code="UNAUTHORIZED",
            status_code=status.HTTP_401_UNAUTHORIZED,
        )
