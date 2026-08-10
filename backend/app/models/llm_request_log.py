"""
Модель лога LLM запросов
"""
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, ForeignKey, Float
from sqlalchemy.sql import func
from ..core.database import Base


class LLMRequestLog(Base):
    """Лог запросов к LLM (обязательно по ТЗ)"""
    __tablename__ = "llm_request_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    provider_id = Column(Integer, ForeignKey("ai_providers.id"), nullable=True, index=True)
    model_id = Column(Integer, ForeignKey("ai_models.id"), nullable=True)
    
    # Запрос
    prompt = Column(Text, nullable=False)
    system_prompt = Column(Text, nullable=True)
    
    # Ответ
    response = Column(Text, nullable=True)
    status = Column(String(50), nullable=False)  # success, error
    error_code = Column(String(100), nullable=True)
    
    # Метрики
    duration_ms = Column(Float, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), index=True)
    
    def __repr__(self):
        return f"<LLMRequestLog(id={self.id}, status='{self.status}', duration_ms={self.duration_ms})>"
