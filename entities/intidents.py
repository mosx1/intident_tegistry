from pydantic import BaseModel


class IntidentsCreate(BaseModel):
    description: str
    source: int
    status: int = 1
    

class IntidentsGet(BaseModel):
    status: int | None = None


class IntidentUpdate(BaseModel):
    id: int
    status: int