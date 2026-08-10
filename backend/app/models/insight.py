"""
Модель Insight
"""
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, JSON
from sqlalchemy.sql import func
from ..core.database import Base


class Insight(Base):
    """Инсайт на основе аналитики"""
    __tablename__ = "insights"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(500), nullable=False)
    description = Column(Text, nullable=False)
    insight_type = Column(String(50), nullable=False)  # trend, warning, opportunity
    metrics_summary = Column(JSON, nullable=True)  # Краткие метрики
    recommendations = Column(JSON, nullable=True)  # Рекомендации
    generated_at = Column(DateTime(timezone=True), server_default=func.now())
    is_read = Column(Boolean, default=False)
    
    def __repr__(self):
        return f"<Insight(id={self.id}, title='{self.title[:30]}...')>"
