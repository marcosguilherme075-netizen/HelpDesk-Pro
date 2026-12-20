from pydantic import BaseModel
from enum import Enum

class Prioridade(str, Enum):
    BAIXA = "baixa"
    MEDIA = "media"
    ALTA = "alta"
    CRITICA = "critica"

class ChamadoCreate(BaseModel):
    titulo: str
    motivo: str
    prioridade: Prioridade

class StatusChamado(str, Enum):
    ABERTO = "aberto"
    EM_ATENDIMENTO = "em_atendimento"
    RESOLVIDO = "resolvido"

class AtualizarStatus(BaseModel):
    status: StatusChamado

class ChamadoResponse(BaseModel):
    id: int
    titulo: str
    motivo: str
    prioridade: Prioridade
    status: StatusChamado