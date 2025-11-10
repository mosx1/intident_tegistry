from abc import ABC, abstractmethod
from typing import TypeVar, Generic, Optional, List, Any
from sqlalchemy.orm import Session
from sqlalchemy import select, update


T = TypeVar('T')

class AbstractRepository(ABC, Generic[T]):
    
    def __init__(self, session: Session) -> None:
        self.session: Session = session

    @property
    @abstractmethod
    def model(self) -> type[T]:
        """Возвращает класс модели SQLAlchemy"""
        pass
    
    def create(self, entity: T) -> T:
        """Создание новой записи"""
        self.session.add(entity)
        self.session.flush()
        self.session.refresh(entity)
        return entity
    
    def get_by_id(self, id: Any) -> Optional[T]:
        """Получение записи по первичному ключу"""
        return self.session.get(self.model, id)
    

    async def get_all(self, limit: int | None = None, offset: int | None = None) -> List[T]:
        """
            Получение всех записей с пагинацией
        """
        stmt = select(self.model)

        if limit:
            stmt = stmt.limit(limit)
        if offset:
            stmt = stmt.offset(offset)

        result = await self.session.execute(stmt)

        return result.scalars().all()
    

    def update(self, id: Any, update_data: dict) -> Optional[T]:
        """Обновление записи"""
        stmt = (
            update(self.model)
            .where(self.model.id == id)
            .values(**update_data)
            .returning(self.model)
        )
        result = self.session.execute(stmt)
        return result.scalar_one_or_none()
    
    
    def get_by_filters(self, **filters) -> List[T]:
        """Фильтрация записей по параметрам"""
        stmt = select(self.model).filter_by(*filters)
        result = self.session.execute(stmt)
        return result.scalars().all()


class BaseRepository(AbstractRepository[T]):

    def __init__(self, model: type[T], session: Session):
        super().__init__(session)
        self._model = model

    def __enter__(self):
        return self
    
    def __exit__(self, _type, _val, _tb):
        return
    
    @property
    def model(self) -> type[T]:
        return self._model