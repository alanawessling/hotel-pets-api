
from pydantic import BaseModel, ConfigDict


class TutorResponse(BaseModel):
    id: int
    nome: str
    telefone: str

    model_config = ConfigDict(from_attributes=True)


class PetResponse(BaseModel):
    id: int
    nome: str
    especie: str
    tutorId: int

    model_config = ConfigDict(from_attributes=True)
