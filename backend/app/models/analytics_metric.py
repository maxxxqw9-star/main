"""
Модель Analytics Metric (таблица analytics_metrics)
"""
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, JSON, ForeignKey, Float, UniqueConstraint
from sqlalchemy.sql import func
from ..core.database import Base


class AnalyticsMetric(Base):
    """Метрики аналитики (имя таблицы строго analytics_metrics)"""
    __tablename__ = "analytics_metrics"
    
    id = Column(Integer, primary_key=True, index=True)
    video_item_id = Column(Integer, ForeignKey("video_items.id"), nullable=True, index=True)
    platform = Column(String(50), nullable=False)  # tiktok, youtube_shorts, instagram_reels
    video_id_external = Column(String(255), nullable=True)  # Внешний ID видео
    topic = Column(String(500), nullable=True)
    hook = Column(String(500), nullable=True)
    duration_sec = Column(Float, nullable=True)
    
    # Метрики
    views = Column(Integer, default=0)
    likes = Column(Integer, default=0)
    comments = Column(Integer, default=0)
    shares = Column(Integer, default=0)
    saves = Column(Integer, default=0)
    watch_time_sec = Column(Float, nullable=True)
    retention_rate = Column(Float, nullable=True)  # 0.0-1.0
    completion_rate = Column(Float, nullable=True)  # 0.0-1.0
    followers_gained = Column(Integer, default=0)
    
    # Метаданные
    publish_time = Column(DateTime(timezone=True), nullable=True)
    subtitles_enabled = Column(Boolean, default=False)
    voiceover_enabled = Column(Boolean, default=False)
    music_enabled = Column(Boolean, default=False)
    
    # Снапшоты
    prompt_template_key = Column(String(100), nullable=True)
    prompt_template_version = Column(Integer, nullable=True)
    used_ai_model_id = Column(Integer, ForeignKey("ai_models.id"), nullable=True)
    
    # Сырые данные из CSV
    raw_payload = Column(JSON, nullable=True)  # Оригинальная строка CSV после парсинга
    
    collected_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    
    # Уникальность для upsert
    __table_args__ = (
        UniqueConstraint('video_item_id', 'platform', 'collected_at', name='uq_video_platform_collected'),
    )
    
    def __repr__(self):
        return f"<AnalyticsMetric(id={self.id}, platform='{self.platform}', views={self.views})>"
