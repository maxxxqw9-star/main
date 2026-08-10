"""
Модель Video AI Profile
"""
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, JSON
from sqlalchemy.sql import func
from ..core.database import Base


class VideoAIProfile(Base):
    """Профиль внешнего AI видео-инструмента"""
    __tablename__ = "video_ai_profiles"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    provider_family = Column(String(100), nullable=False)  # runway, pika, stability и т.д.
    prompt_style = Column(String(100), nullable=False)  # cinematic, animated, realistic
    negative_prompt_template = Column(Text, nullable=True)
    duration_min_sec = Column(Integer, default=8)  # Минимум 8 секунд (глобальное ограничение)
    duration_max_sec = Column(Integer, default=60)  # Максимум 60 секунд (глобальное ограничение)
    aspect_ratio_default = Column(String(20), default="9:16")
    style_notes = Column(Text, nullable=True)
    constraints = Column(Text, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<VideoAIProfile(id={self.id}, name='{self.name}')>"
