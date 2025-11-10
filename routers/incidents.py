from typing import Any, List
from fastapi import APIRouter, Depends

from db.tables import Incidents
from db.db import get_session

from repository.intidents import IntidentsRepository

from entities.intidents import IntidentsCreate, IntidentsGet, IntidentUpdate


router = APIRouter(prefix="/incidents")


@router.post("/create", response_model=None)
async def create(data: IntidentsCreate, session=Depends(get_session)) -> dict[str, str]:
    """
        Создает инцидент
    """
    with IntidentsRepository(session) as repository:
        
        repository.create(
            Incidents(
                description = data.description,
                source = data.source,
                status = data.status
            )
        )

        await repository.session.commit()
        
    return {'success': 'Успешно создан инцидент'}



@router.post("/get", response_model=None)
async def get(data: IntidentsGet, session=Depends(get_session)):
    """
        Возвращает  список инцидентов.
        Поддерживает фильтр по статусу
    """
    with IntidentsRepository(session) as repository:
        if data.status:
            intidents: list[Incidents] = await repository.get_by_filters(status=data.status)
        else:
            intidents: list[Incidents] = await repository.get_all()
        
        if len(intidents) > 0:
            
            return [item.__dict__ for item in intidents]

        else:

            return {'error': 'Не найдено ни одного инцидента по запросу'}


@router.post("/update", response_model=None)
async def update(data: IntidentUpdate, session=Depends(get_session)) -> dict[str, str]:
    """
        Обновляет статус инцидента
    """
    with IntidentsRepository(session) as repository:

        repository.update(
            data.id,
            status = data.status
        )

        await repository.session.commit()
    
    return {'success': 'Статус инцидента успешно обновлен'}