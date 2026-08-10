"""
API для работы с AI моделями и генерации ответов
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Dict, Any, Optional
from ..core.database import get_db
from ..models.ai_model import AIModel
from ..services.ai_service import AIService
from pydantic import BaseModel, Field

router = APIRouter()


class ChatMessage(BaseModel):
    """Сообщение для чата"""
    role: str = Field(..., description="Роль: system, user, assistant")
    content: str = Field(..., description="Содержимое сообщения")


class ChatRequest(BaseModel):
    """Запрос на генерацию ответа"""
    model_id: int = Field(..., description="ID модели")
    messages: List[ChatMessage] = Field(..., description="Сообщения для отправки")
    temperature: Optional[float] = Field(None, ge=0, le=2, description="Температура генерации")
    max_tokens: Optional[int] = Field(None, ge=1, le=32000, description="Максимум токенов")
    stream: bool = Field(False, description="Потоковый режим")
    json_response: bool = Field(False, description="Требовать JSON ответ")


class ChatResponse(BaseModel):
    """Ответ от AI"""
    model_id: int
    content: str
    finish_reason: Optional[str] = None
    usage: Optional[Dict[str, int]] = None


@router.post("/chat", response_model=ChatResponse)
async def chat_completion(
    request: ChatRequest,
    db: Session = Depends(get_db)
):
    """
    Сгенерировать ответ с помощью AI модели
    
    Отправляет сообщения выбранной модели и возвращает ответ.
    Поддерживает потоковый режим и JSON ответы.
    """
    ai_service = AIService(db)
    
    # Конвертируем сообщения в формат dict
    messages = [{"role": msg.role, "content": msg.content} for msg in request.messages]
    
    try:
        response = await ai_service.generate_response(
            model_id=request.model_id,
            messages=messages,
            temperature=request.temperature,
            max_tokens=request.max_tokens,
            stream=request.stream,
            json_response=request.json_response,
        )
        
        # Извлекаем контент из ответа (формат зависит от провайдера)
        if "choices" in response and len(response["choices"]) > 0:
            content = response["choices"][0]["message"]["content"]
            finish_reason = response["choices"][0].get("finish_reason")
            usage = response.get("usage")
        elif "message" in response:  # Ollama формат
            content = response["message"]["content"]
            finish_reason = "stop" if response.get("done") else None
            usage = None
        else:
            content = str(response)
            finish_reason = None
            usage = None
        
        return ChatResponse(
            model_id=request.model_id,
            content=content,
            finish_reason=finish_reason,
            usage=usage,
        )
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка генерации: {str(e)}")


@router.get("/{model_id}/test")
async def test_model_connection(
    model_id: int,
    db: Session = Depends(get_db)
):
    """
    Проверить подключение к модели
    
    Тестирует соединение с провайдером и доступность модели.
    """
    ai_service = AIService(db)
    
    try:
        is_connected = await ai_service.test_model_connection(model_id)
        
        if not is_connected:
            raise HTTPException(
                status_code=503,
                detail="Не удалось подключиться к модели. Проверьте настройки провайдера."
            )
        
        return {"model_id": model_id, "status": "connected"}
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка проверки: {str(e)}")


@router.get("/{model_id}/info")
async def get_model_info(
    model_id: int,
    db: Session = Depends(get_db)
):
    """
    Получить информацию о модели
    
    Возвращает детальную информацию о модели и её провайдере.
    """
    ai_service = AIService(db)
    model = ai_service.get_model(model_id)
    
    if not model:
        raise HTTPException(status_code=404, detail="Модель не найдена")
    
    return {
        "id": model.id,
        "name": model.name,
        "model_name": model.model_name,
        "provider": {
            "id": model.provider.id,
            "name": model.provider.name,
            "type": model.provider.type.value,
        },
        "capabilities": {
            "context_length": model.context_length,
            "max_tokens": model.max_tokens,
            "temperature_default": model.temperature_default,
            "supports_json": model.supports_json,
            "supports_tools": model.supports_tools,
            "supports_system_messages": model.supports_system_messages,
        },
        "is_active": model.is_active,
    }
