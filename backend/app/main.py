
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from enum import Enum
from sqlalchemy.orm import Session

from .database import SessionLocal
from . import models


app = FastAPI()


# Conexão com o banco de dados
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Enumerações
class Prioridade(str, Enum):
    BAIXA = "baixa"
    MEDIA = "media"
    ALTA = "alta"
    CRITICA = "critica"


class StatusChamado(str, Enum):
    ABERTO = "aberto"
    EM_ATENDIMENTO = "em_atendimento"
    RESOLVIDO = "resolvido"


# Modelos de entrada
class Chamado(BaseModel):
    titulo: str
    motivo: str
    prioridade: Prioridade


class AtualizarStatus(BaseModel):
    status: StatusChamado


# Rota inicial
@app.get("/")
def inicio():
    return {"mensagem": "Bem-vindo ao HelpDesk Pro!"}


# Listar todos os chamados
@app.get("/tickets")
def listar_chamados(db: Session = Depends(get_db)):
    return db.query(models.Ticket).all()


# Buscar chamado por ID
@app.get("/tickets/{ticket_id}")
def buscar_chamado(
    ticket_id: int,
    db: Session = Depends(get_db)
):
    chamado = db.query(models.Ticket).filter(
        models.Ticket.id == ticket_id
    ).first()

    if chamado is None:
        raise HTTPException(
            status_code=404,
            detail="Chamado não encontrado"
        )

    return chamado


# Criar chamado
@app.post("/tickets")
def criar_chamado(
    chamado: Chamado,
    db: Session = Depends(get_db)
):
    novo_chamado = models.Ticket(
        titulo=chamado.titulo,
        motivo=chamado.motivo,
        prioridade=chamado.prioridade,
        status="aberto"
    )

    db.add(novo_chamado)
    db.commit()
    db.refresh(novo_chamado)

    return novo_chamado


# Atualizar status do chamado
@app.put("/tickets/{ticket_id}")
def atualizar_chamado(
    ticket_id: int,
    dados: AtualizarStatus,
    db: Session = Depends(get_db)
):
    chamado = db.query(models.Ticket).filter(
        models.Ticket.id == ticket_id
    ).first()

    if chamado is None:
        raise HTTPException(
            status_code=404,
            detail="Chamado não encontrado"
        )

    chamado.status = dados.status

    db.commit()
    db.refresh(chamado)

    return chamado


# Excluir chamado
@app.delete("/tickets/{ticket_id}")
def excluir_chamado(
    ticket_id: int,
    db: Session = Depends(get_db)
):
    chamado = db.query(models.Ticket).filter(
        models.Ticket.id == ticket_id
    ).first()

    if chamado is None:
        raise HTTPException(
            status_code=404,
            detail="Chamado não encontrado"
        )

    db.delete(chamado)
    db.commit()

    return {"mensagem": "Chamado excluído com sucesso"}
