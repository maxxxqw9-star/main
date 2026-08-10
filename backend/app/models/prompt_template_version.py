"""
Модель версии шаблона промта
"""
from sqlalchemy import Column, Integer, String, Text, DateTime, JSON, ForeignKey
from sqlalchemy.sql import func
from ..core.database import Base


class PromptTemplateVersion(Base):
    """Версия шаблона промта"""
    __tablename__ = "prompt_template_versions"
    
    id = Column(Integer, primary_key=True, index=True)
    template_key = Column(String(100), nullable=False, index=True)  # Ссылка на key в prompt_templates
    version_number = Column(Integer, nullable=False)
    content = Column(Text, nullable=False)
    variables = Column(JSON, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    created_by = Column(String(100), default="admin")  # Для MVP всегда "admin"
    
    def __repr__(self):
        return f"<PromptTemplateVersion(id={self.id}, template_key='{self.template_key}', version={self.version_number})>"
