from pydantic import BaseModel


class ConstruccionCreate(BaseModel):
    obra: str
    responsable: str
    fechaInicio: str


class ConstruccionSchema(BaseModel):
    id: int
    obra: str
    responsable: str
    fechaInicio: str