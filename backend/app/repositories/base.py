"""
Базовый репозиторий с CRUD операциями
"""
from typing import Generic, TypeVar, Type, Optional, List
from sqlalchemy import select, delete
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import Base

ModelType = TypeVar("ModelType", bound=Base)


class BaseRepository(Generic[ModelType]):
    """Базовый репозиторий для CRUD операций"""

    def __init__(self, model: Type[ModelType], db_session: AsyncSession):
        self.model = model
        self.db_session = db_session

    async def get(self, id: int) -> Optional[ModelType]:
        """Получить запись по ID"""
        result = await self.db_session.execute(
            select(self.model).where(self.model.id == id)
        )
        return result.scalar_one_or_none()

    async def get_multi(
        self, skip: int = 0, limit: int = 100
    ) -> List[ModelType]:
        """Получить список записей с пагинацией"""
        result = await self.db_session.execute(
            select(self.model).offset(skip).limit(limit)
        )
        return list(result.scalars().all())

    async def create(self, obj_in: dict) -> ModelType:
        """Создать новую запись"""
        obj = self.model(**obj_in)
        self.db_session.add(obj)
        await self.db_session.commit()
        await self.db_session.refresh(obj)
        return obj

    async def update(self, db_obj: ModelType, obj_in: dict) -> ModelType:
        """Обновить существующую запись"""
        for field, value in obj_in.items():
            if hasattr(db_obj, field):
                setattr(db_obj, field, value)
        self.db_session.add(db_obj)
        await self.db_session.commit()
        await self.db_session.refresh(db_obj)
        return db_obj

    async def remove(self, id: int) -> None:
        """Удалить запись по ID"""
        await self.db_session.execute(
            delete(self.model).where(self.model.id == id)
        )
        await self.db_session.commit()
