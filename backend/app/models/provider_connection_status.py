"""
Модель статуса подключения провайдера
"""
from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Float, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..core.database import Base


class ProviderConnectionStatus(Base):
    """Статус подключения к провайдеру"""
    __tablename__ = "provider_connection_statuses"
    
    id = Column(Integer, primary_key=True, index=True)
    provider_id = Column(Integer, ForeignKey("ai_providers.id", ondelete="CASCADE"), nullable=False, index=True)
    status = Column(String(50), nullable=False)  # "ok" или "error"
    error_message = Column(String(1000), nullable=True)
    checked_at = Column(DateTime(timezone=True), server_default=func.now())
    response_time_ms = Column(Float, nullable=True)  # Время ответа в мс
    
    # Связи
    provider = relationship("AIProvider", back_populates="connection_statuses")
    
    def __repr__(self):
        return f"<ProviderConnectionStatus(provider_id={self.provider_id}, status='{self.status}')>"
