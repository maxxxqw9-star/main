"""
Интеграция с AI провайдерами через HTTP
Универсальный клиент для работы с разными LLM провайдерами
"""
import httpx
import json
from typing import Optional, List, Dict, Any, AsyncGenerator
from ..models.ai_provider import AIProvider, ProviderType
from ..models.ai_model import AIModel


class LLMClient:
    """Универсальный клиент для работы с AI моделями"""
    
    def __init__(self, provider: AIProvider, model: AIModel, api_key: str):
        self.provider = provider
        self.model = model
        self.api_key = api_key
        self.base_url = provider.base_url.rstrip('/')
        self.timeout = httpx.Timeout(timeout=provider.timeout)
    
    async def chat_completion(
        self,
        messages: List[Dict[str, str]],
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        stream: bool = False,
        json_response: bool = False,
        tools: Optional[List[Dict]] = None,
    ) -> Dict[str, Any]:
        """
        Отправить запрос на генерацию ответа
        
        Args:
            messages: Список сообщений в формате [{"role": "user", "content": "..."}]
            temperature: Температура генерации
            max_tokens: Максимальное количество токенов
            stream: Потоковый режим
            json_response: Требовать JSON в ответе
            tools: Список инструментов (functions)
        
        Returns:
            Ответ от модели
        """
        url = f"{self.base_url}/v1/chat/completions"
        
        headers = self._get_headers()
        
        payload = {
            "model": self.model.model_name,
            "messages": messages,
            "temperature": temperature or self.model.temperature_default,
            "max_tokens": max_tokens or self.model.max_tokens,
            "stream": stream,
        }
        
        # Добавляем параметры если модель их поддерживает
        if json_response and self.model.supports_json:
            if self.provider.type == ProviderType.OPENAI_COMPATIBLE:
                payload["response_format"] = {"type": "json_object"}
        
        if tools and self.model.supports_tools:
            payload["tools"] = tools
        
        # Для Ollama адаптируем формат
        if self.provider.type == ProviderType.OLLAMA:
            url = f"{self.base_url}/api/chat"
            payload = self._convert_to_ollama_format(payload)
        
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            if stream:
                return await self._stream_request(client, url, headers, payload)
            else:
                response = await client.post(url, headers=headers, json=payload)
                response.raise_for_status()
                return response.json()
    
    async def _stream_request(
        self, 
        client: httpx.AsyncClient, 
        url: str, 
        headers: Dict, 
        payload: Dict
    ) -> AsyncGenerator[str, None]:
        """Потоковый запрос"""
        async with client.stream("POST", url, headers=headers, json=payload) as response:
            response.raise_for_status()
            async for line in response.aiter_lines():
                if line.startswith("data: "):
                    data = line[6:]
                    if data.strip() == "[DONE]":
                        break
                    try:
                        yield json.loads(data)
                    except json.JSONDecodeError:
                        continue
    
    def _get_headers(self) -> Dict[str, str]:
        """Получить заголовки для запроса"""
        headers = {
            "Content-Type": "application/json",
        }
        
        if self.provider.type == ProviderType.OPENAI_COMPATIBLE:
            headers["Authorization"] = f"Bearer {self.api_key}"
        elif self.provider.type == ProviderType.OLLAMA:
            # Ollama не требует API ключ по умолчанию
            pass
        
        return headers
    
    def _convert_to_ollama_format(self, payload: Dict) -> Dict:
        """Конвертировать формат OpenAI в формат Ollama"""
        return {
            "model": self.model.model_name,
            "messages": payload["messages"],
            "stream": payload.get("stream", False),
            "options": {
                "temperature": payload.get("temperature", 0.7),
                "num_predict": payload.get("max_tokens", 4096),
            }
        }
    
    async def test_connection(self) -> bool:
        """Проверить подключение к провайдеру"""
        url = f"{self.base_url}/v1/models"
        
        if self.provider.type == ProviderType.OLLAMA:
            url = f"{self.base_url}/api/tags"
        
        headers = self._get_headers()
        
        try:
            async with httpx.AsyncClient(timeout=self.timeout) as client:
                response = await client.get(url, headers=headers)
                return response.status_code == 200
        except Exception:
            return False
