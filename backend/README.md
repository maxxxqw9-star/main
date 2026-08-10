# AI Video Prompt & Analytics Engine

Backend сервер для управления AI провайдерами, моделями и генерации ответов.

## Архитектура

```
backend/
├── app/
│   ├── api/              # API роутеры (FastAPI)
│   │   ├── auth.py       # Аутентификация
│   │   ├── providers.py  # Управление провайдерами
│   │   ├── models.py     # Управление моделями
│   │   ├── onboarding.py # Онбординг
│   │   └── ai_chat.py    # AI чат (новый!)
│   ├── core/             # Ядро приложения
│   │   ├── config.py     # Конфигурация
│   │   ├── database.py   # База данных
│   │   └── encryption.py # Шифрование API ключей
│   ├── integrations/     # Интеграции с внешними сервисами
│   │   ├── __init__.py
│   │   └── llm_client.py # Универсальный LLM клиент (новый!)
│   ├── models/           # SQLAlchemy модели
│   ├── repositories/     # Репозитории для доступа к БД
│   ├── schemas/          # Pydantic схемы
│   ├── services/         # Бизнес-логика
│   │   ├── provider_service.py
│   │   └── ai_service.py # AI сервис (новый!)
│   └── main.py           # Точка входа
├── requirements.txt
├── Dockerfile
└── entrypoint.sh
```

## Возможности

### ✅ Реализовано

1. **Управление AI провайдерами**
   - CRUD операции для провайдеров
   - Поддержка типов: OpenAI-compatible, Ollama, Custom HTTP
   - Шифрование API ключей (Fernet)
   - Источники ключей: Database или Environment variables

2. **Управление AI моделями**
   - CRUD операции для моделей
   - Настройка параметров: context_length, max_tokens, temperature
   - Флаги возможностей: supports_json, supports_tools, supports_system_messages

3. **Генерация ответов (AI Chat)**
   - Универсальный клиент для работы с разными провайдерами
   - Поддержка потокового режима (streaming)
   - JSON response формат
   - Автоматическая конвертация форматов (OpenAI ↔ Ollama)
   - Тестирование подключения к моделям

4. **Безопасность**
   - Шифрование API ключей перед сохранением в БД
   - PBKDF2HMAC для генерации ключа шифрования
   - Разделение источников ключей (БД / переменные окружения)

## API Endpoints

### Providers (`/api/providers`)
- `GET /` - Список провайдеров
- `GET /{id}` - Получить провайдера
- `POST /` - Создать провайдера
- `PUT /{id}` - Обновить провайдера
- `DELETE /{id}` - Удалить провайдера

### Models (`/api/models`)
- `GET /` - Список моделей
- `GET /{id}` - Получить модель
- `POST /` - Создать модель
- `PUT /{id}` - Обновить модель
- `DELETE /{id}` - Удалить модель

### AI Chat (`/api/ai`) **НОВОЕ!**
- `POST /chat` - Сгенерировать ответ от AI модели
- `GET /{model_id}/test` - Проверить подключение к модели
- `GET /{model_id}/info` - Получить информацию о модели

## Пример использования

### 1. Создание провайдера

```bash
curl -X POST http://localhost:8000/api/providers \
  -H "Content-Type: application/json" \
  -d '{
    "name": "My Ollama",
    "type": "ollama",
    "base_url": "http://localhost:11434",
    "api_key_source": "env",
    "timeout": 60
  }'
```

### 2. Создание модели

```bash
curl -X POST http://localhost:8000/api/models \
  -H "Content-Type: application/json" \
  -d '{
    "provider_id": 1,
    "name": "Llama 3",
    "model_name": "llama3:8b",
    "context_length": 8192,
    "max_tokens": 4096,
    "supports_json": true
  }'
```

### 3. Генерация ответа

```bash
curl -X POST http://localhost:8000/api/ai/chat \
  -H "Content-Type: application/json" \
  -d '{
    "model_id": 1,
    "messages": [
      {"role": "system", "content": "You are a helpful assistant."},
      {"role": "user", "content": "Hello! How are you?"}
    ],
    "temperature": 0.7,
    "max_tokens": 1000
  }'
```

### 4. Тестирование подключения

```bash
curl http://localhost:8000/api/ai/1/test
```

## Запуск

### Локально

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Docker

```bash
docker build -t ai-video-backend ./backend
docker run -p 8000:8000 --env-file .env ai-video-backend
```

## Документация

После запуска сервера доступна интерактивная документация:
- Swagger UI: http://localhost:8000/api/docs
- ReDoc: http://localhost:8000/redoc

## Переменные окружения

Создайте файл `.env`:

```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/ai_video_prompt
APP_SECRET=your_secret_key_min_32_characters_long
DEBUG=true
CORS_ORIGINS=["http://localhost:3000"]

# Опционально: API ключи провайдеров
OPENAI_API_KEY=sk-...
ANTHROPIC_API_KEY=...
OLLAMA_BASE_URL=http://localhost:11434
```

## Технологический стек

- **FastAPI** - Web фреймворк
- **SQLAlchemy** - ORM для работы с БД
- **PostgreSQL** - База данных
- **Pydantic** - Валидация данных
- **Cryptography** - Шифрование API ключей
- **HTTPX** - Асинхронный HTTP клиент
- **Docker** - Контейнеризация
