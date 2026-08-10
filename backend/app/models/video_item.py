"""
Модель Video Item (результат генерации)
"""
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, JSON, ForeignKey, Float
from sqlalchemy.sql import func
from ..core.database import Base


class VideoItem(Base):
    """Сгенерированный видео-элемент"""
    __tablename__ = "video_items"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # Входные данные
    topic = Column(String(500), nullable=False)
    niche = Column(String(255), nullable=False)
    target_audience = Column(String(500), nullable=False)
    tone = Column(String(100), nullable=False)
    platform = Column(String(50), nullable=False)  # tiktok, youtube_shorts, instagram_reels
    language = Column(String(50), nullable=False)
    target_duration_sec = Column(Integer, nullable=False)
    subtitles_enabled = Column(Boolean, default=False)
    voiceover_enabled = Column(Boolean, default=False)
    music_enabled = Column(Boolean, default=False)
    on_screen_text_enabled = Column(Boolean, default=False)
    video_ai_profile_id = Column(Integer, ForeignKey("video_ai_profiles.id"), nullable=True)
    content_goal = Column(Text, nullable=True)
    
    # Снапшоты (строго по ТЗ)
    prompt_template_key = Column(String(100), nullable=True)
    prompt_template_version = Column(Integer, nullable=True)
    used_system_prompt_snapshot = Column(Text, nullable=True)  # Полный текст системного промта на момент генерации
    used_ai_model_id = Column(Integer, ForeignKey("ai_models.id"), nullable=True)
    
    # Результат генерации
    generated_data = Column(JSON, nullable=True)  # Полный JSON ответа
    warnings = Column(JSON, nullable=True)  # Список предупреждений
    moderation_result = Column(JSON, nullable=True)  # Результат модерации
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        return f"<VideoItem(id={self.id}, topic='{self.topic[:30]}...')>"
