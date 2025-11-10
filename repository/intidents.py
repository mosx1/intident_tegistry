from .common import BaseRepository
from db.tables import Incidents


class IntidentsRepository(BaseRepository[Incidents]):
     
    def __init__(self, session) -> None:
        super().__init__(Incidents, session)