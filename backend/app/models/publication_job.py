"""
Модель Publication Job
"""
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, JSON, ForeignKey, Enum as SQLEnum
from sqlalchemy.sql import func
import enum
from ..core.database import Base


class PublicationStatus(str, enum.Enum):
    """Статус публикации"""
    DRAFT = "draft"
    READY = "ready"
    PUBLISHED = "published"
    FAILED = "failed"


class Visibility(str, enum.Enum):
    """Видимость публикации"""
    PUBLIC = "public"
    PRIVATE = "private"
    UNLISTED = "unlisted"


class PublicationJob(Base):
    """Задача публикации"""
    __tablename__ = "publications"
    
    id = Column(Integer, primary_key=True, index=True)
    video_item_id = Column(Integer, ForeignKey("video_items.id"), nullable=False, index=True)
    platform = Column(String(50), nullable=False)  # tiktok, youtube_shorts, instagram_reels
    
    # Контент для публикации
    title = Column(String(500), nullable=False)
    description = Column(Text, nullable=False)
    hashtags = Column(JSON, nullable=True)  # Список хэштегов
    
    # Настройки
    visibility = Column(SQLEnum(Visibility), default=Visibility.PUBLIC)
    ai_content_disclosure = Column(Boolean, default=False)  # Раскрытие AI-контента
    
    # Статус
    status = Column(SQLEnum(PublicationStatus), default=PublicationStatus.DRAFT)
    error_message = Column(Text, nullable=True)
    
    # Снапшоты
    published_at = Column(DateTime(timezone=True), nullable=True)
    external_url = Column(String(500), nullable=True)  # Ссылка на опубликованный контент
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<PublicationJob(id={self.id}, platform='{self.platform}', status='{self.status}')>"
