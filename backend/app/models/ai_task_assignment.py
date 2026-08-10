"""
Модель назначения задач на AI модели
"""
from sqlalchemy import Column, Integer, ForeignKey, DateTime
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from ..core.database import Base


class AITaskAssignment(Base):
    """Назначение моделей на задачи"""
    __tablename__ = "ai_task_assignments"
    
    id = Column(Integer, primary_key=True, index=True)
    
    # 9 ключей задач (1 default + 8 специфичных)
    default_model_id = Column(Integer, ForeignKey("ai_models.id"), nullable=True)
    idea_generator_model_id = Column(Integer, ForeignKey("ai_models.id"), nullable=True)
    script_generator_model_id = Column(Integer, ForeignKey("ai_models.id"), nullable=True)
    video_prompt_generator_model_id = Column(Integer, ForeignKey("ai_models.id"), nullable=True)
    analytics_generator_model_id = Column(Integer, ForeignKey("ai_models.id"), nullable=True)
    insight_generator_model_id = Column(Integer, ForeignKey("ai_models.id"), nullable=True)
    metadata_generator_model_id = Column(Integer, ForeignKey("ai_models.id"), nullable=True)
    moderation_checker_model_id = Column(Integer, ForeignKey("ai_models.id"), nullable=True)
    content_planner_model_id = Column(Integer, ForeignKey("ai_models.id"), nullable=True)
    
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now())
    
    def __repr__(self):
        return f"<AITaskAssignment(id={self.id})>"
