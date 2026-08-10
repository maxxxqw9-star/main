# AI Video Prompt & Analytics Engine

MVP-проект для генерации промтов для AI-видео, аналитики и подготовки материалов к публикации.

## 🚀 Быстрый старт

### Вариант 1: Через ярлык (Windows)

1. Откройте папку `launcher`
2. Запустите `install_launcher.bat` (от имени администратора)
3. На рабочем столе появятся два ярлыка:
   - **Start AI Video Prompt Engine** — запуск проекта
   - **Stop AI Video Prompt Engine** — остановка проекта
4. Нажмите **Start** и дождитесь открытия браузера

### Вариант 2: Вручную через Docker

```bash
# Клонировать репозиторий
git clone <your-repo-url>
cd ai-video-prompt-engine

# Скопировать .env.example в .env и настроить
cp .env.example .env
# Отредактируйте .env, особенно ADMIN_PASSWORD и APP_SECRET

# Запустить
docker compose up -d

# Дождаться готовности (2-3 минуты)
# Открыть http://localhost:3000
```

## 🔐 Первый вход

- Пароль по умолчанию: `change_me` (указан в `.env.example`)
- **Смените пароль в production!**

## 📁 Структура проекта

```
.
├── backend/                 # Python/FastAPI backend
│   ├── app/
│   │   ├── core/           # Конфигурация, БД, шифрование
│   │   ├── api/            # API endpoints
│   │   ├── models/         # SQLAlchemy модели
│   │   ├── schemas/        # Pydantic схемы
│   │   ├── services/       # Бизнес-логика
│   │   ├── repositories/   # Доступ к БД
│   │   └── integrations/   # Внешние интеграции
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/               # Next.js/TypeScript frontend
│   ├── src/
│   │   ├── app/           # Страницы (App Router)
│   │   ├── components/    # React компоненты
│   │   ├── lib/          # Утилиты
│   │   └── types/        # TypeScript типы
│   ├── Dockerfile
│   └── package.json
├── launcher/              # Windows launcher
│   ├── install_launcher.bat
│   ├── start.bat / start.vbs
│   ├── stop.bat / stop.vbs
│   └── icon.ico
├── config/                # Конфигурационные файлы
│   └── providers.example.yaml
├── storage/               # Локальное хранилище (MVP)
├── docker-compose.yml
└── .env.example
```

## 🛠 Добавление AI-моделей

### Через UI (рекомендуется)

1. Откройте `/models` в веб-интерфейсе
2. Добавьте провайдера (OpenAI, Ollama, Custom HTTP)
3. Добавьте модели
4. Назначьте модели на задачи (9 типов задач + default)

### Через YAML импорт

1. Скопируйте `config/providers.example.yaml`
2. Заполните своими данными
3. Импортируйте через кнопку "Import YAML" на странице `/models`

**Важно:** API-ключи в YAML будут зашифрованы при импорте.

## 📊 Аналитика

### Импорт CSV

1. Откройте `/analytics`
2. Загрузите CSV файл со статистикой
3. Сопоставьте колонки через dropdown (ручной маппинг)
4. Данные импортируются с upsert логикой

### Формат CSV

Поддерживаются UTF-8 CSV с разделителем `,` или `;` (автоопределение).
Максимальный размер: 10 MB.

## 🎨 Промт-шаблоны

Страница `/templates` позволяет:
- Просматривать 8 стандартных шаблонов
- Редактировать содержимое
- Создавать версии автоматически
- Откатываться к предыдущим версиям
- Дублировать шаблоны
- Тестировать с переменными

### Переменные в шаблонах

Используйте `{{variable_name}}`:
- `{{niche}}`, `{{target_audience}}`, `{{tone}}`
- `{{platform}}`, `{{language}}`, `{{duration_min}}`, `{{duration_max}}`
- `{{analytics_summary}}`, `{{top_hooks}}`, `{{top_topics}}`
- И другие (см. документацию в UI)

## 🚪 Публикации

MVP поддерживает только **ManualPublisherAdapter**:
- Система готовит тексты, хэштеги, описания
- Кнопки копирования в один клик
- Реальная публикация — вручную пользователем

Официальные адаптеры (TikTok, YouTube, Instagram) — только интерфейсы-заглушки.

## 🔧 Конфигурация

### Переменные окружения (.env)

| Переменная | Описание | Пример |
|------------|----------|--------|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql://user:pass@localhost:5432/db` |
| `APP_SECRET` | Секрет для шифрования (мин. 32 символа) | `change_this_secret_key_in_production` |
| `ADMIN_PASSWORD` | Пароль для входа | `change_me` |
| `FRONTEND_URL` | URL фронтенда | `http://localhost:3000` |
| `BACKEND_URL` | URL бэкенда | `http://localhost:8000` |
| `STORAGE_PATH` | Путь к хранилищу | `./storage` |
| `OPENAI_API_KEY` | Ключ OpenAI (пример) | `sk-your-key-here` |
| `ANTHROPIC_API_KEY` | Ключ Anthropic (пример) | `sk-ant-your-key-here` |
| `GOOGLE_API_KEY` | Ключ Google (пример) | `your-key-here` |
| `OLLAMA_BASE_URL` | URL Ollama | `http://localhost:11434` |

## 🗄 Backup и восстановление БД

### Создать backup

```bash
docker compose exec postgres pg_dump -U postgres ai_video_prompt > backup_$(date +%Y%m%d_%H%M%S).sql
```

### Восстановить из backup

```bash
docker compose exec -T postgres psql -U postgres ai_video_prompt < backup_YYYYMMDD_HHMMSS.sql
```

## 🏥 Health check

- Frontend: http://localhost:3000/api/health
- Backend: http://localhost:8000/api/health

## 📝 Error codes

| Код | Описание |
|-----|----------|
| `NO_ACTIVE_LLM` | Нет активной AI-модели |
| `INVALID_VIDEO_PROFILE` | Некорректный профиль видео-инструмента |
| `LLM_TIMEOUT` | Таймаут запроса к LLM |
| `LLM_INVALID_JSON` | LLM вернула невалидный JSON |
| `PROVIDER_UNREACHABLE` | Провайдер недоступен |
| `INVALID_API_KEY` | Неверный API-ключ |
| `MODEL_NOT_FOUND` | Модель не найдена |
| `PROVIDER_INACTIVE` | Провайдер деактивирован |
| `VALIDATION_ERROR` | Ошибка валидации данных |
| `UNAUTHORIZED` | Неавторизованный доступ |
| `NOT_FOUND` | Ресурс не найден |

## ✅ Acceptance Checklist

- [ ] Single-User авторизация (ADMIN_PASSWORD)
- [ ] AI Provider Manager (CRUD, тест подключения, импорт/экспорт YAML)
- [ ] Маскирование ключей (sk-********abcd)
- [ ] Шифрование ключей (Fernet)
- [ ] Task Assignments (9 задач + fallback)
- [ ] Video AI Profiles (валидация 8-60 сек)
- [ ] LLM Gateway (3 адаптера, retry, fallback JSON parser)
- [ ] Prompt Templates (версионирование, тестирование)
- [ ] Генерация промтов (строгий JSON по ТЗ)
- [ ] Аналитика (CSV import, ручной маппинг, upsert)
- [ ] Инсайты (генерация через LLM)
- [ ] Публикации (ManualPublisherAdapter)
- [ ] Onboarding (проверка готовности)
- [ ] Windows Launcher (без консоли)

## 📄 Лицензия

MIT

---

**Проект НЕ генерирует видео.**  
Пользователь создает видео во внешних AI-инструментах (Runway, Pika, Stability и др.).  
Проект только генерирует промты и материалы для публикации.
