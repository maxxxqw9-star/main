"""
Модель Prompt Template
"""
from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, JSON
from sqlalchemy.sql import func
from ..core.database import Base


class PromptTemplate(Base):
    """Шаблон промта"""
    __tablename__ = "prompt_templates"
    
    id = Column(Integer, primary_key=True, index=True)
    key = Column(String(100), nullable=False, unique=True, index=True)  # idea_generator, script_generator и т.д.
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    content = Column(Text, nullable=False)  # Текст шаблона с {{variables}}
    variables = Column(JSON, nullable=True)  # Список переменных: ["niche", "target_audience", ...]
    version = Column(Integer, default=1)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    def __repr__(self):
        return f"<PromptTemplate(id={self.id}, key='{self.key}')>"
