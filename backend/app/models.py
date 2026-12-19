from sqlalchemy import Column, Integer, String
from .database import Base


class Ticket(Base):
    __tablename__ = "tickets"    
    id = Column(Integer, primary_key=True, index=True) 
    titulo = Column(String, nullable=False)   
    motivo = Column(String, nullable=False)
    prioridade = Column(String, nullable=False)
    status = Column(String, nullable=False, default="aberto")