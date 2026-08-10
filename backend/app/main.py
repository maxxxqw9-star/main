"""
Главный файл приложения FastAPI
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .core.config import settings
from .core.database import Base, init_db
from .api import auth, providers, models, onboarding, ai_chat

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    openapi_url="/api/openapi.json",
    docs_url="/api/docs",
)


@app.on_event("startup")
async def startup_event():
    """Инициализация при запуске приложения"""
    # Создание таблиц БД
    init_db()


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Роутеры
app.include_router(auth.router, prefix="/api/auth", tags=["Auth"])
app.include_router(providers.router, prefix="/api/providers", tags=["Providers"])
app.include_router(models.router, prefix="/api/models", tags=["Models"])
app.include_router(onboarding.router, prefix="/api/onboarding", tags=["Onboarding"])
app.include_router(ai_chat.router, prefix="/api/ai", tags=["AI Chat"])


@app.get("/api/health")
async def health_check():
    """Проверка здоровья сервиса"""
    return {"status": "ok", "version": settings.VERSION}


@app.get("/")
async def root():
    """Корневой эндпоинт"""
    return {"message": "AI Video Prompt & Analytics Engine API", "docs": "/api/docs"}
