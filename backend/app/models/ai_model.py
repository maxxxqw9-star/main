"""
Модель AI модели
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey, Text, Float
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..core.database import Base


class AIModel(Base):
    """AI модель"""
    __tablename__ = "ai_models"
    
    id = Column(Integer, primary_key=True, index=True)
    provider_id = Column(Integer, ForeignKey("ai_providers.id", ondelete="CASCADE"), nullable=False, index=True)
    name = Column(String(255), nullable=False)  # Отображаемое имя
    model_name = Column(String(255), nullable=False)  # Техническое имя модели
    context_length = Column(Integer, default=8192)
    max_tokens = Column(Integer, default=4096)
    temperature_default = Column(Float, default=0.7)
    supports_json = Column(Boolean, default=False)
    supports_tools = Column(Boolean, default=False)
    supports_system_messages = Column(Boolean, default=True)
    is_active = Column(Boolean, default=True)
    notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Связи
    provider = relationship("AIProvider", back_populates="models")
    
    def __repr__(self):
        return f"<AIModel(id={self.id}, name='{self.name}', model_name='{self.model_name}')>"
