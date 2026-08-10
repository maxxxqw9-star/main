"""
Модель AI провайдера
"""
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, Enum as SQLEnum
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
import enum
from ..core.database import Base


class APIKeySource(str, enum.Enum):
    """Источник API-ключа"""
    ENV = "env"
    DATABASE = "database"


class ProviderType(str, enum.Enum):
    """Тип провайдера"""
    OPENAI_COMPATIBLE = "openai_compatible"
    OLLAMA = "ollama"
    CUSTOM_HTTP = "custom_http"


class AIProvider(Base):
    """AI провайдер"""
    __tablename__ = "ai_providers"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    type = Column(SQLEnum(ProviderType), nullable=False)
    base_url = Column(String(500), nullable=False)
    api_key_source = Column(SQLEnum(APIKeySource), default=APIKeySource.DATABASE)
    api_key_env = Column(String(255), nullable=True)  # Имя переменной окружения
    encrypted_api_key = Column(Text, nullable=True)  # Зашифрованный ключ
    timeout = Column(Integer, default=30)  # Таймаут в секундах
    is_active = Column(Boolean, default=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Связи
    models = relationship("AIModel", back_populates="provider", cascade="all, delete-orphan")
    connection_statuses = relationship("ProviderConnectionStatus", back_populates="provider", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<AIProvider(id={self.id}, name='{self.name}', type='{self.type}')>"
